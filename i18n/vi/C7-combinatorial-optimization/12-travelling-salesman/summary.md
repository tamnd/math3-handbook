---
title: "Tóm tắt"
source: content/C7-combinatorial-optimization/12-travelling-salesman/summary.md
source_hash: "0ada29ba"
translator: agent
reviewed_by: ""
---

- Khi không có bất đẳng thức tam giác, không thuật toán đa thức nào có một tỉ số, kể cả $2^n$, nếu P $\neq$ NP (@prop:trsp-no-ratio). Khi có nó, các lối tắt không bao giờ làm một hành trình khép kín dài hơn (@lem:trsp-shortcut).
- Nhân đôi một cây khung rẻ nhất cho tỉ số 2 (@thm:trsp-double-tree). Một cặp ghép hoàn hảo rẻ nhất trên các đỉnh bậc lẻ thay cho bản sao thứ hai cho tỉ số $\frac32$ (@thm:trsp-christofides).
- Bài toán nới lỏng theo lộ trình con yêu cầu bậc 2 tại mỗi đỉnh và ít nhất 2 cạnh trong mỗi lát cắt (@def:trsp-subtour-lp). Một lát cắt nhỏ nhất tìm ra một bất đẳng thức bị vi phạm (@prop:trsp-separation).
- *Cột mốc:* lộ trình của thuật toán có chi phí nhiều nhất bằng $\frac32 - \frac1n$ lần giá trị của bài toán nới lỏng (@thm:trsp-milestone). Chứng minh đặt $\frac{n-1}{n} x$ vào đa diện cây khung và $\frac12 x$ vào tập đa diện $T$-nối.
- Các 1-cây với các giá tốt nhất trên các đỉnh cho cùng một cận với bài toán nới lỏng (@thm:trsp-held-karp). Một phép leo tìm các giá như vậy mà chỉ dùng các cây khung (@alg:trsp-ascent).
- Hai tam giác với ba đường đi dài có các thương $\operatorname{opt} / \operatorname{sub}$ tiến tới $\frac43$ (@prop:trsp-gap-example). Đây có phải là trường hợp xấu nhất hay không thì vẫn là câu hỏi mở. Một dải các cây cho thấy tỉ số $\frac32$ của thuật toán là tốt nhất có thể (@prop:trsp-tight).
- Cùng phương pháp đó cho tỉ số $\frac53$ với một đường đi có hai đầu cho trước (@thm:trsp-path). Với chi phí có chiều, các phủ chu trình cho $\lfloor \log_2 n \rfloor$ (@thm:trsp-asymmetric).
- Ở dưới $\frac32$, một cây ngẫu nhiên cho tỉ số $\frac32 - \varepsilon$ với $\varepsilon > 10^{-36}$, kết quả này ta phát biểu kèm nguồn (Mục 12.9).
- Nhánh và cắt tìm được lộ trình tốt nhất (@alg:trsp-branch-and-cut). Các giá và các bề rộng ở mỗi nút cuối là một chứng minh mà một chương trình nhỏ có thể kiểm tra (@prop:trsp-certificate).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c(uv)$ | chi phí của cặp đỉnh $uv$, có bất đẳng thức tam giác | @sec:trsp-first |
| $\operatorname{opt}$ | giá trị tối ưu của một thể hiện, tức là chi phí nhỏ nhất của một lộ trình | @sec:trsp-first |
| $T$, $M$ | một cây khung rẻ nhất, và một cặp ghép hoàn hảo rẻ nhất trên các đỉnh bậc lẻ của nó | @sec:trsp-christofides |
| $S$ | tập các đỉnh có bậc lẻ trong $T$ | @sec:trsp-christofides |
| $x(\delta(U))$ | tổng các tọa độ $x_e$ của một vectơ $x$ trên các phần tử $e$ của lát cắt $\delta(U)$ | @sec:trsp-subtour |
| $\operatorname{sub}$ | giá trị của bài toán nới lỏng theo lộ trình con | @sec:trsp-subtour |
| $p_v$ | giá của đỉnh $v$ | @sec:trsp-subtour |
| $y_U$ | biến đối ngẫu của lát cắt $\delta(U)$, tức là bề rộng của một hào | @sec:trsp-subtour |
| $L(p)$ | cận của một 1-cây rẻ nhất với các giá $p$ | @sec:trsp-held-karp |
| $G_k$ | hai tam giác được nối bằng ba đường đi, mỗi đường có $k$ cạnh | @sec:trsp-gap |
| $W$ | tập các đỉnh có tính chẵn lẻ sai đối với một đường đi | @sec:trsp-variants |
| $r_e$ | chi phí của $e$ trừ đi các giá và các bề rộng của nó | @sec:trsp-computing |
