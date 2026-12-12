import numpy
import numpy.typing


def gauss_jordan(
        A: numpy.typing.NDArray[numpy.float64],
        b: numpy.typing.NDArray[numpy.float64]
        ) -> tuple[numpy.typing.NDArray[numpy.float64], numpy.typing.NDArray[numpy.float64], list[int]]:
    A_red = A.copy()
    b_red = b.copy()
    K = b_red.shape[0]  # number of equations (rows)
    L = A_red.shape[1]  # number of unknowns (columns)
    k = 0
    l = 0
    free: list[int] = []

    while l < L and k < K:
        # Find the row with the max pivot value
        max_k = int(k + numpy.argmax(abs(A_red[k:, l])))
        if abs(A_red[max_k, l]) < 0.001:
            # No non-zero pivot values in this column, pass to next column
            free.append(l)
            l += 1
            continue

        if max_k != k:
            # Swap rows to move the max pivot value to the current row
            b_red[[k, max_k]] = b_red[[max_k, k]]
            A_red[[k, max_k]] = A_red[[max_k, k]]

        # Divide the k-th equation by A[k,l] (normalize the pivot value to 1)
        b_red[k] /= A_red[k, l]
        A_red[k, :] /= A_red[k, l]

        # Subtract A[i, l] times k-th equation from the i-th equation
        for i in range(K):
            if i == k:
                continue
            f = A_red[i, l]
            A_red[i, :] -= A_red[k, :] * f
            b_red[i] -= b_red[k] * f

        # Move on to the next pivot value.
        k += 1
        l += 1

    # Remaining unknowns are all free
    for i in range(l, L):
        free.append(i)
    
    return A_red, b_red, free
