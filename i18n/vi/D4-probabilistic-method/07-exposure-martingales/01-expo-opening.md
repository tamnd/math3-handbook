---
title: Một số đếm cách trung bình của nó bao xa
source: content/D4-probabilistic-method/07-exposure-martingales/01-expo-opening.md
source_hash: "64715348"
translator: agent
reviewed_by: ""
---

Chương 3 chặn khoảng cách từ một số đếm đến trung bình của nó bằng phương sai. Bất đẳng thức Chebyshev cho $\mathbb{P}(|X - \mathbb{E}X| \ge t) \le \mathrm{Var}(X)/t^2$, một đuôi giảm như $t^{-2}$. Nhiều số đếm trong đồ thị ngẫu nhiên có đuôi giảm như $e^{-c t^2}$. Chương này chứng minh những đuôi như vậy cho các hàm mà ta không tính được phương sai.

## Câu hỏi

Gọi $\chi(G)$ là sắc số của một đồ thị $G$ (D1, @def:chromatic-number), và cho $G = G(n, p)$. Không có công thức nào cho $\mathbb{E}[\chi(G)]$ hay phương sai của $\chi(G)$. Dù vậy, P3, @ex:mart-chromatic vẫn chỉ ra rằng
$$ \mathbb{P}\big( |\chi(G) - \mathbb{E}[\chi(G)]| \ge \lambda \sqrt{n - 1} \big) \le 2 e^{-\lambda^2/2} \qquad \text{với } \lambda > 0 . $$
Chứng minh làm lộ đồ thị từng đỉnh một. Sau đỉnh $k$, nó lấy trung bình có điều kiện của $\chi(G)$ khi biết các cạnh giữa $k$ đỉnh đầu tiên. Các trung bình này tạo thành một martingale với các bước có độ lớn không quá 1, và bất đẳng thức Azuma-Hoeffding (P3, @prop:mart-azuma) kết thúc chứng minh.

Cận này đúng với mọi $p$, và chứng minh của nó không cần biết gì về trung bình. Nhưng cửa sổ $\lambda \sqrt{n}$ vô dụng khi $\chi$ nhỏ. Trong @fig:expo-opening, sắc số bằng 2 hoặc 3, và với $n = 400$ cửa sổ vào khoảng $20 \lambda$.

## Các mẫu cho thấy gì

Trong @fig:expo-opening, bậc trung bình là $(n - 1) p$, bằng 1.4 khi $n = 50$ và 1.8 khi $n = 400$. Một đồ thị có $\chi \le 2$ khi và chỉ khi nó không có chu trình độ dài lẻ. Một chu trình cố định độ dài $k$ xuất hiện với xác suất $p^k$, và có $n (n - 1) \cdots (n - k + 1)/(2k)$ chu trình độ dài $k$ trên $[n]$. Vậy số trung bình các chu trình độ dài $k$ gần với $((n - 1) p)^k/(2k)$, và các chu trình lẻ trở nên phổ biến khi $n$ tăng.

Bậc trung bình $n^{0.1}$ tiến ra vô cùng, nên với $n$ lớn hơn nhiều, sắc số vượt quá 3. Câu hỏi là whp nó nhận bao nhiêu giá trị. @thm:expo-shamir-spencer trả lời: nhiều nhất bốn, với $p = n^{-\alpha}$ và mỗi $\alpha > 5/6$ cố định.

## Kế hoạch của chương

Phương pháp có ba phần, và chương này biến mỗi phần thành một công cụ.

1. Viết hàm thành số hạng cuối của một martingale. Với một hàm $f$ của các biến độc lập $\xi_1, \dots, \xi_N$, các trung bình có điều kiện $\mathbb{E}[f \mid \xi_1, \dots, \xi_k]$ tạo thành martingale Doob của P3, @prop:mart-examples. Với $G(n, p)$, các biến là các cặp hoặc các đỉnh, và martingale là một martingale phơi bày (@sec:expo-exposure).
2. Chặn các bước của nó. Nếu việc đổi $\xi_k$ làm $f$ thay đổi không quá $c_k$ thì bước thứ $k$ của martingale nằm trong một khoảng có độ dài không quá $c_k$.
3. Chặn đuôi. Bổ đề Hoeffding (P1, @lem:lln-hoeffding-lemma) chặn mômen mũ của mỗi bước, và tích của các cận này cho bất đẳng thức hiệu bị chặn, @thm:expo-bounded-differences.

@sec:expo-chromatic và @sec:expo-applications dùng công cụ này cho sắc số, số độc lập, các hộp rỗng và các tập trong hình lập phương. @sec:expo-talagrand chứng minh bất đẳng thức Talagrand, và @sec:expo-lis dùng nó để được cửa sổ $n^{1/4}$ thay cho $n^{1/2}$ với dãy con tăng dài nhất. @sec:expo-limits chỉ ra phương pháp dừng ở đâu.

::: check chk:expo-opening
1. Với $n = 400$ và $\lambda = 2$, cận của P3 cho khoảng nào quanh $\mathbb{E}[\chi(G)]$, và với xác suất nào?
2. Hãy tìm số trung bình các tam giác của $G(n, n^{-0.9})$ với $n = 400$. Một tam giác có giải thích được phần lớn các mẫu có $\chi = 3$ trong @fig:expo-opening không?
3. Vì sao một hàm thay đổi không quá 1 khi một đỉnh đổi các cạnh của nó lại cho một martingale với các bước có độ lớn không quá 1?
:::
