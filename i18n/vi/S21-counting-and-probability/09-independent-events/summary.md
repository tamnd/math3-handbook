---
title: Tóm tắt
source: content/S21-counting-and-probability/09-independent-events/summary.md
source_hash: "3d187ab7"
translator: agent
reviewed_by: ""
---

1. Hai biến cố $A$ và $B$ là độc lập khi $P(A \cap B) = P(A) \cdot P(B)$. Với $P(B) > 0$, điều này có nghĩa là $P(A \mid B) = P(A)$: tin về $B$ không thay đổi xác suất của $A$.
2. Để kiểm tra tính độc lập, hãy tính $P(A)$, $P(B)$ và $P(A \cap B)$ rồi so sánh. Một câu chuyện không phải là một phép kiểm tra: “tổng bằng 7” và “xúc xắc đỏ ra 6” là độc lập, nhưng “tổng bằng 8” và “xúc xắc đỏ ra 6” thì không.
3. Nếu $A$ và $B$ độc lập, thì $A$ và $B^{c}$, $A^{c}$ và $B$, và $A^{c}$ và $B^{c}$ cũng độc lập.
4. Các biến cố xung khắc có xác suất dương không bao giờ độc lập, vì $P(A \cap B) = 0 < P(A) \cdot P(B)$. Các biến cố xung khắc cho công thức cộng cho “hoặc”, và các biến cố độc lập cho quy tắc tích cho “và”.
5. Các biến cố có xác suất 0 hoặc 1 độc lập với mọi biến cố.
6. Ba biến cố trở lên là độc lập toàn phần khi quy tắc tích đúng cho mọi nhóm từ hai biến cố trở lên trong số đó. Độc lập từng đôi là chưa đủ.
7. Trong $n$ phép thử độc lập với xác suất thành công $p$, xác suất có ít nhất một lần thành công là $1 - (1 - p)^n$. Điều này giải bài toán của de Méré: 4 lần gieo một con xúc xắc cho khoảng 0.518, và 24 lần gieo hai con xúc xắc cho khoảng 0.491.
8. Một đồng xu không nhớ quá khứ của nó. Sau một chuỗi mặt ngửa, xác suất ra mặt sấp vẫn là $\frac{1}{2}$.
9. Các bộ phận mắc nối tiếp hoạt động với xác suất $p_1 p_2 \cdots p_n$, và các bộ phận mắc song song với xác suất $1 - (1 - p_1) \cdots (1 - p_n)$. Các công thức này sai khi một nguyên nhân có thể làm cho nhiều bộ phận cùng hỏng.
