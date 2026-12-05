def solution(A):
    N = len(A)

    # An empty array has no values (and A[0] below would crash)
    if N == 0:
        return 0

    # Sorting puts equal values next to each other
    A.sort()

    # The first value always counts
    count = 1
    for i in range(1, N):
        # A new value starts wherever it differs from the one before it
        if A[i] != A[i - 1]:
            count = count + 1

    return count