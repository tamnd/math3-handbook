---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/04-flows-cuts/summary.md
source_hash: "921e6ad0"
translator: agent
reviewed_by: ""
---

- Một lát cắt phân số là một nghiệm đối ngẫu của bài toán luồng. Có một lát cắt ở một độ cao $\theta$ không đắt hơn nó (@thm:fcut-lp-duality).
- Một luồng là tổng của nhiều nhất $m$ đường đi và chu trình, với các lượng nguyên nếu luồng nguyên (@thm:fcut-decomposition).
- Thuật toán đẩy và gán nhãn lại giữ một tiền luồng và các độ cao, và tìm một luồng lớn nhất trong $O(n^2 m)$ bước (@thm:fcut-push-relabel).
- Một luồng rẻ nhất khi và chỉ khi $D_f$ không có chu trình âm, và khi và chỉ khi có các giá sao cho các chi phí rút gọn có dấu đúng (@thm:fcut-optimality).
- Các đường đi ngắn nhất liên tiếp cho một luồng rẻ nhất với mỗi giá trị gặp được dọc đường (@thm:fcut-successive). Bài toán phân công cần $n$ đường đi ngắn nhất.
- Triệt tiêu các chu trình có trung bình nhỏ nhất cần $O(n m^2 \log n)$ vòng với mọi dữ liệu thực (@thm:fcut-mean-cycle).
- Có thể gỡ chồng chéo (uncross) các lát cắt (@lem:fcut-cut-submodular). Vì thế một cây có $n - 1$ cạnh cho thấy một lát cắt nhỏ nhất giữa mỗi hai đỉnh, và $n - 1$ luồng tìm ra cây đó (@thm:fcut-gomory-hu).
- Các thứ tự kề lớn nhất tìm một lát cắt cực tiểu toàn cục mà không cần luồng (@thm:fcut-stoer-wagner).
- Phép co ngẫu nhiên trả về một lát cắt cực tiểu toàn cục cố định với xác suất ít nhất là $\frac{2}{n(n-1)}$. Vậy có nhiều nhất $\frac{n(n-1)}{2}$ lát cắt như thế (@thm:fcut-karger).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $u(a)$ | khả năng thông qua của cung hoặc cạnh $a$ | @sec:fcut-program |
| $\operatorname{ex}_f(v)$ | lượng dư của $v$, phần $f$ đưa vào trừ phần nó lấy ra | @sec:fcut-program |
| $D_f$ | mạng thặng dư của luồng $f$ | @sec:fcut-program |
| $\bar a$ | cung ngược của cung $a$ trong mạng thặng dư | @sec:fcut-program |
| $U_\theta$ | tập các đỉnh ở dưới độ cao $\theta$ | @sec:fcut-program |
| $h(v)$ | độ cao của đỉnh $v$ | @sec:fcut-push-relabel |
| $b(v)$ | lượng cung cấp của đỉnh $v$ | @sec:fcut-costs |
| $c(f)$ | chi phí của một luồng $f$, tổng các chi phí $c(a) f(a)$ | @sec:fcut-costs |
| $\gamma(k)$ | chi phí nhỏ nhất của một luồng có giá trị $k$ | @sec:fcut-successive |
| $\varepsilon(f)$ | số $\varepsilon$ nhỏ nhất với các chi phí rút gọn ít nhất là $-\varepsilon$ trong $D_f$ | @sec:fcut-mean-cycle |
| $\lambda(x, y)$ | khả năng thông qua của một lát cắt nhỏ nhất giữa $x$ và $y$ | @sec:fcut-opening |
| $\lambda(G)$ | khả năng thông qua của một lát cắt cực tiểu toàn cục của $G$ | @sec:fcut-global |
