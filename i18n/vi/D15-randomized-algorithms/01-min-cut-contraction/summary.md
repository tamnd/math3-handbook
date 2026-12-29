---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/01-min-cut-contraction/summary.md
source_hash: "e0d193d8"
translator: agent
reviewed_by: ""
---

- Một thuật toán ngẫu nhiên hóa chạy trên một máy RAM theo từ có thể rút thêm các số ngẫu nhiên đều (@def:mcut-random-ram). Một thuật toán Las Vegas luôn đúng, và thời gian chạy của nó là ngẫu nhiên (@def:mcut-las-vegas). Một thuật toán Monte Carlo có một cận thời gian, và nó đúng với xác suất ít nhất là $q(n)$ (@def:mcut-monte-carlo).
- Một thuật toán Las Vegas được dừng khi đã chạy gấp đôi thời gian trung bình của nó là một thuật toán Monte Carlo có sai số nhiều nhất là $1/2$ (@prop:mcut-stop-early). Một thuật toán Monte Carlo mà các câu trả lời kiểm tra được trở thành một thuật toán Las Vegas có thời gian trung bình nhiều nhất là $(t + t')/q$ (@prop:mcut-check-restart).
- Với sai số một phía, $k$ lần chạy độc lập thất bại với xác suất nhiều nhất là $(1 - q)^k \le e^{-qk}$, nên $\lceil \ln(1/\delta)/q \rceil$ lần chạy cho sai số $\delta$ (@prop:mcut-amplify).
- Phép co một cạnh của một đa đồ thị gộp hai đầu của cạnh đó, giữ các cạnh song song và bỏ các khuyên (@def:mcut-contraction). Thuật toán co cạnh co các cạnh ngẫu nhiên đều cho đến khi còn hai đỉnh (@alg:mcut-contract).
- Một phép co cạnh không bao giờ làm lát cắt nhỏ nhất nhỏ đi, và mỗi đỉnh có bậc ít nhất là $\lambda(G)$. Vậy một lát cắt nhỏ nhất cố định sống sót với xác suất ít nhất là $\prod_{i=3}^{n} (1 - 2/i) = 2/(n(n - 1))$ (@thm:mcut-karger), và $\lceil \binom{n}{2} \ln n \rceil$ lần chạy tìm được một lát cắt nhỏ nhất với xác suất ít nhất là $1 - 1/n$.
- Các biến cố ứng với các lát cắt nhỏ nhất khác nhau rời nhau, nên một đa đồ thị liên thông có nhiều nhất $\binom{n}{2}$ lát cắt nhỏ nhất, và chu trình $C_n$ có đúng số đó (@cor:mcut-count). Với $2\alpha = r$ là một số nguyên, có nhiều nhất $(2^{r-1} - 1)\binom{n}{r}$ lát cắt $\alpha$-nhỏ nhất, ít hơn $n^{2\alpha}$ (@prop:mcut-near-minimum).
- Thuật toán Karger-Stein co xuống $\lceil 1 + n/\sqrt{2} \, \rceil$ đỉnh hai lần, gọi đệ quy trên cả hai kết quả và giữ lát cắt nhỏ hơn (@alg:mcut-karger-stein). Nó thành công với xác suất ít nhất là $1/(\log_2 n + 19)$ trong $O(n^2 \log n)$ bước, và $O(\log^2 n)$ lần chạy cho sai số $1/n$ trong $O(n^2 \log^3 n)$ bước (@thm:mcut-karger-stein).
- Thuật toán Kruskal trên một thứ tự ngẫu nhiên đều của các cạnh, được dừng khi còn hai cây, là thuật toán co cạnh (@prop:mcut-kruskal). Với các trọng số ngẫu nhiên, lát cắt đến từ cây khung nhỏ nhất khi bỏ cạnh nặng nhất của nó.
- Karger tìm một lát cắt nhỏ nhất của một đồ thị có trọng số trong $O(m \log^3 n)$ bước với xác suất cao, bằng các phép xếp cây (@thm:mcut-karger-near-linear, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda(G)$ | kích thước của một lát cắt nhỏ nhất của một đa đồ thị $G$, số cạnh ít nhất giữa hai phía của một lát cắt | @sec:mcut-kinds |
| $G/e$ | đa đồ thị mà phép co cạnh $e$ của $G$ cho, giữ các cạnh song song và bỏ các khuyên | @sec:mcut-contraction |
