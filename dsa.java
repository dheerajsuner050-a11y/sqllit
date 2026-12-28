import java.util.*;

public class dsa{

    // Q1. Two Sum: return indices of two numbers that add up to target.
    // Time O(n), Space O(n)
    static int[] twoSum(int[] a, int target) {
        Map<Integer, Integer> seen = new HashMap<>();   // value -> index
        for (int i = 0; i < a.length; i++) {
            Integer j = seen.get(target - a[i]);
            if (j != null) return new int[]{j, i};
            seen.put(a[i], i);
        }
        return new int[]{};
    }

    // Q2. Reverse an array in place. Time O(n), Space O(1)
    static void reverse(int[] a) {
        for (int i = 0, j = a.length - 1; i < j; i++, j--) {
            int t = a[i];
            a[i] = a[j];
            a[j] = t;
        }
    }

    // Q3. Binary search in a sorted array. Time O(log n), Space O(1)
    static int binarySearch(int[] a, int key) {
        int low = 0, high = a.length - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;           // avoids overflow
            if (a[mid] == key) return mid;
            if (a[mid] < key) low = mid + 1;
            else high = mid - 1;
        }
        return -1;
    }

    // Q4. Maximum subarray sum (Kadane). Array must be non-empty.
    // Time O(n), Space O(1)
    static int maxSubArray(int[] a) {
        int current = a[0], best = a[0];
        for (int i = 1; i < a.length; i++) {
            current = Math.max(a[i], current + a[i]);
            best = Math.max(best, current);
        }
        return best;
    }

    // Q5. Check for balanced brackets (input has brackets only).
    // Time O(n), Space O(n)
    static boolean isBalanced(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(') stack.push(')');
            else if (c == '[') stack.push(']');
            else if (c == '{') stack.push('}');
            else if (stack.isEmpty() || stack.pop() != c) return false;
        }
        return stack.isEmpty();
    }

    // Q6. Reverse a linked list. Time O(n), Space O(1)
    static class Node {
        int data;
        Node next;
        Node(int data, Node next) { this.data = data; this.next = next; }
    }

    static Node reverseList(Node head) {
        Node prev = null;
        while (head != null) {
            Node next = head.next;
            head.next = prev;
            prev = head;
            head = next;
        }
        return prev;
    }

    public static void main(String[] args) {
        System.out.println("Q1: " + Arrays.toString(twoSum(new int[]{2, 7, 11, 15}, 9)));

        int[] arr = {1, 2, 3, 4, 5};
        reverse(arr);
        System.out.println("Q2: " + Arrays.toString(arr));

        System.out.println("Q3: " + binarySearch(new int[]{10, 20, 30, 40, 50}, 40));
        System.out.println("Q4: " + maxSubArray(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4}));
        System.out.println("Q5: " + isBalanced("{[()]}"));

        Node head = reverseList(new Node(1, new Node(2, new Node(3, null))));
        System.out.print("Q6:");
        for (Node n = head; n != null; n = n.next) System.out.print(" " + n.data);
        System.out.println();
    }
}
