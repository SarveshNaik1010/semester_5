#include <stdio.h>
#include <time.h>

// ================= Brute Force Approach =================
int findMajorityElementBruteForce(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        int count = 0;
        for (int j = 0; j < n; j++) {
            if (arr[j] == arr[i]) {
                count++;
            }
        }
        if (count > n / 2) {
            return arr[i];
        }
    }
    return -1; // No majority element
}

// ================= Divide and Conquer Approach =================
int countInRange(int arr[], int num, int left, int right) {
    int count = 0;
    for (int i = left; i <= right; i++) {
        if (arr[i] == num) {
            count++;
        }
    }
    return count;
}

int majorityElementDivideConquer(int arr[], int left, int right) {
    if (left == right) {
        return arr[left];
    }

    int mid = (left + right) / 2;

    int leftMajor = majorityElementDivideConquer(arr, left, mid);
    int rightMajor = majorityElementDivideConquer(arr, mid + 1, right);

    if (leftMajor == rightMajor) {
        return leftMajor;
    }

    int leftCount = countInRange(arr, leftMajor, left, right);
    int rightCount = countInRange(arr, rightMajor, left, right);

    int size = right - left + 1;
    if (leftCount > size / 2) return leftMajor;
    if (rightCount > size / 2) return rightMajor;

    return -1;
}

// ================= Main Program =================
int main() {
    int arr[] = {
        4, 12, 4, 18, 4, 2, 4,
        18, 14, 10, 4, 1, 11, 4, 12, 4, 4,
        2, 4, 4, 8, 11, 6, 4, 4, 4, 19,
        4, 3, 4, 4, 16, 4, 4, 20, 4, 16,
        15, 4, 4, 7, 3, 4, 7, 4, 4, 4,
        4, 4, 4, 8, 4, 4, 5, 17, 4, 4,
        4, 4, 19, 20, 17, 4, 4, 4, 4, 1,
        9, 3, 4, 4, 9, 4, 4, 4, 4, 1,
        4, 4, 4, 15, 5, 4, 4, 2, 5, 19,
        4, 4, 11, 4, 18, 4, 4, 9, 4, 4,
        18, 4, 4, 8, 4, 4, 13, 6, 3, 16,
        2, 1, 4, 4, 13, 20, 12, 14, 9, 4,
        4, 4, 4, 4, 8, 4, 4, 4, 4, 4,
        4, 4, 4, 4, 5, 4, 4, 4, 20, 4, 5, 10, 4,
        4, 15, 4, 4, 4, 4, 3, 4, 4, 4,
        19, 4, 4, 4, 4, 4, 4, 4, 7, 15,
        4, 6, 4, 12, 4, 10, 4, 4, 4, 13,
        4, 4, 4, 16, 10, 4, 6, 2, 17, 11,
        4, 4, 4, 4, 4, 4, 14, 4, 1, 17,
    };
  int n = sizeof(arr) / sizeof(arr[0]);

    // -------- Brute Force --------
    clock_t start_bf = clock();
    int majority_bf = findMajorityElementBruteForce(arr, n);
    clock_t end_bf = clock();

    double time_bf = ((double)(end_bf - start_bf)) / CLOCKS_PER_SEC;

    printf("========== Brute Force Approach ==========\n");
    if (majority_bf != -1)
        printf("Majority Element: %d\n", majority_bf);
    else
        printf("No Majority Element found\n");
    printf("Execution Time: %f seconds\n\n", time_bf);

    // -------- Divide and Conquer --------
    clock_t start_dc = clock();
    int majority_dc = majorityElementDivideConquer(arr, 0, n - 1);
    clock_t end_dc = clock();

    double time_dc = ((double)(end_dc - start_dc)) / CLOCKS_PER_SEC;

    printf("========== Divide and Conquer Approach ==========\n");
    if (majority_dc != -1)
        printf("Majority Element: %d\n", majority_dc);
    else
        printf("No Majority Element found\n");
    printf("Execution Time: %f seconds\n", time_dc);

    return 0;
}
