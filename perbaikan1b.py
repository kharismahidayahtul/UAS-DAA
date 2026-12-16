P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]

def interpolation_search(A, K):
    i, j = 0, len(A) - 1

    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i if A[i] == K else -1

        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])

        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1

    return -1

print("Kp =", interpolation_search(P, 19))
print("Kq =", interpolation_search(Q, 11))
print("P, K=50:", interpolation_search(P, 50))
print("Q, K=100:", interpolation_search(Q, 100))