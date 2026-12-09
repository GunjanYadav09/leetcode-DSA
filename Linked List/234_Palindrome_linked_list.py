class Solution(object):
    def isPalindrome(self, head):
        
        if head is None or head.next is None:
            return True

        # Step 1: Find middle
        slow = head
        fast = head

        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Reverse second half
        prev = None
        current = slow.next

        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        # Step 3: Compare both halves
        left = head
        right = prev

        while right is not None:
            if left.val != right.val:
                return False

            left = left.next
            right = right.next

        return True