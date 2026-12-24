---
title: Nơi martingale dừng lại
source: content/D4-probabilistic-method/07-exposure-martingales/07-expo-limits.md
source_hash: "e2e0bd7c"
translator: agent
reviewed_by: ""
---

Bất đẳng thức hiệu bị chặn chặn độ phân tán của một hàm quanh trung bình của nó. Nó không cho biết trung bình nằm ở đâu. Với $\chi(G(n, 1/2))$, nó cho một cửa sổ cỡ $\sqrt{n}$, trong khi giá trị nằm gần $n/(2 \log_2 n)$. Để tìm giá trị này, Bollobás [@bollobas1988] dùng martingale phơi bày của $Y$, số lớn nhất các clique rời nhau theo cạnh có cỡ $k$ gần $2 \log_2 n$. Hàm $Y$ là Lipschitz theo cạnh, nên một khi $\mathbb{E} Y$ lớn thì xác suất không có clique cỡ $k$ nào không quá $e^{-n^{2 - o(1)}}$. Cận dưới cho $\mathbb{E} Y$ cần một cận cho đuôi dưới, chủ đề của Chương 9 về bất đẳng thức Janson.

Một giới hạn thứ hai là hằng số Lipschitz trong trường hợp xấu nhất. Số tam giác có thể thay đổi tới $n - 2$ khi một cạnh thay đổi, nhưng trong một đồ thị thưa, một cạnh điển hình chỉ nằm trong ít tam giác. Kim và Vu [@kimvu2000] chứng minh sự tập trung cho các đa thức của những biến độc lập theo ảnh hưởng trung bình của các biến. Cận của họ áp dụng được cho số đồ thị con trong các đồ thị ngẫu nhiên thưa.

Chương này không bàn đến phương pháp entropy, các bất đẳng thức Efron-Stein và Poincaré, các bất đẳng thức Sobolev lôgarit, hay sự tập trung Gauss. Tập P8, Xác suất nhiều chiều, trình bày những chủ đề này, cùng với bất đẳng thức Talagrand trên một không gian tích tổng quát [@talagrand1995].

::: check chk:expo-limits
1. Với $n = 10^6$, hãy so sánh nửa độ rộng $\sqrt{n}$ của cửa sổ cho $\chi(G(n, 1/2))$ với $n/(2 \log_2 n)$.
2. Trong $G(n, p)$ với $p = n^{-1/2}$, trung bình có bao nhiêu tam giác chứa một cạnh cho trước, và trường hợp xấu nhất là bao nhiêu?
:::
