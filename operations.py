import numpy as np

def main():
    try:
        arr = np.array([1, 2, 3, 4, 5, 6])
        print("Original Array:", arr)

        reshaped = arr.reshape(2, 3)
        print("\nReshaped Array (2x3):\n", reshaped)

        print("\nFirst element:", arr[0])
        print("Last two elements:", arr[-2:])
        print("Elements from index 1 to 4:", arr[1:5])

        print("\nArray + 5:", arr + 5)
        print("Array * 2:", arr * 2)
        print("Array squared:", arr ** 2)

        arr2 = np.array([10, 20, 30, 40, 50, 60])
        print("\nElement-wise addition:", arr + arr2)
        print("Element-wise multiplication:", arr * arr2)

        print("\nSum of elements:", np.sum(arr))
        print("Mean of elements:", np.mean(arr))
        print("Maximum element:", np.max(arr))
        print("Minimum element:", np.min(arr))

        print("\nElements greater than 3:", arr[arr > 3])

        unsorted_arr = np.array([5, 2, 9, 1, 7])
        print("\nUnsorted array:", unsorted_arr)
        print("Sorted array:", np.sort(unsorted_arr))

    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    main()