---
title: "Đáp án bài kiểm tra"
source: content/P8-high-dimensional-probability/99-back/01-p8-answers.md
source_hash: "e0f8e651"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án cho @sec:p8-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $A^\top A$ có các hàng $(25, 20)$ và $(20, 25)$, với các giá trị riêng 45 và 5. Vậy các giá trị kỳ dị là $\sqrt{45}$ và $\sqrt{5}$, và chuẩn toán tử là $\sqrt{45} \approx 6.71$. Chuẩn Frobenius là $\sqrt{9 + 16 + 25} = \sqrt{50} \approx 7.07$, cũng bằng $\sqrt{45 + 5}$. (A1, Mục 13.2 và 13.4.)
2. Giá trị riêng lớn nhất của một ma trận đối xứng là giá trị lớn nhất của $\langle Ax, x\rangle$ trên các vectơ đơn vị $x$. Với mỗi vectơ đó, $\langle Bx, x\rangle - \langle Ax, x\rangle = \langle (B - A)x, x\rangle \ge 0$. (A1, Mục 12.4 và 12.6.)
3. Mặt cầu đóng và bị chặn trong $\mathbb{R}^n$, nên nó compact và hoàn toàn bị chặn. Gọi $a$ là giá trị lớn nhất của $|f|$ trên $S$, đạt được tại điểm $x$, và chọn $y \in M$ với $|x - y| \le \frac{1}{2}$. Khi đó $a = |f(x)| \le |f(y)| + |f(x - y)| \le 1 + \frac{a}{2}$, nên $a \le 2$. (N3, Mục 4.3, 4.5 và 7.5.)
4. $\mathbb{E}[Y^2] = \int_0^\infty 2t\,\mathbb{P}(Y > t)\,dt \le \int_0^\infty 4te^{-t^2}\,dt = 2$. (N6, Mục 7.6, và P1, Mục 4.8.)
5. Hình cầu bán kính $1 - 1/n$ có thể tích bằng $(1 - 1/n)^n$ lần thể tích của hình cầu đơn vị. Vậy xác suất là $1 - (1 - 1/n)^n$, và giới hạn của nó là $1 - 1/e \approx 0.632$. (N6, Mục 11.1 và 11.4.)
6. Bất đẳng thức Hölder với các số mũ $\frac{3}{2}$ và 3 cho $\mathbb{E}[X^2] \le \mathbb{E}[|X|]^{2/3}\,\mathbb{E}[X^4]^{1/3}$. Lấy lũy thừa bậc ba của hai vế, ta được khẳng định cần chứng minh. (N6, Mục 8.2.)
7. Nếu $K$ rỗng thì điều kiện sai với mỗi $x$, nên $K$ khác rỗng. Nếu $x$ không thuộc $K$ thì có một siêu phẳng tách ngặt điểm $x$ khỏi tập lồi đóng $K$. Khi đó có một $y$ với $\langle x, y\rangle > \sup_{z \in K}\langle z, y\rangle$, và ta gặp mâu thuẫn. (N7, Mục 4.6.)
8. Theo bất đẳng thức Cauchy-Schwarz, $\sum_i |x_i| = \sum_{x_i \ne 0} 1 \cdot |x_i| \le \sqrt{s}\,|x|$. Tổng này là giá trị lớn nhất của $\langle x, y\rangle$ trên mọi $y$ với $\max_i |y_i| \le 1$. Giá trị đó đạt được tại vectơ gồm các dấu của các $x_i$. (A1, Mục 10.1, và N7, Mục 3.4 và 4.3.)
9. Số mặt ngửa $S$ có kỳ vọng 50 và phương sai 25. Bất đẳng thức Chebyshev cho $\mathbb{P}(|S - 50| \ge 20) \le 25/400 = 0.0625$. Bất đẳng thức Hoeffding cho $\mathbb{P}(S - 50 \ge 20) \le e^{-2 \cdot 20^2/100} = e^{-8} \approx 0.00034$. (P1, Mục 4.6 và 10.3.)
10. $\mathbb{E}[e^{\lambda g}] = e^{\lambda^2/2}$. Theo bất đẳng thức Markov, $\mathbb{P}(g \ge t) \le e^{-\lambda t + \lambda^2/2}$ với $\lambda \ge 0$, và $\lambda = t$ cho cận cần tìm. Theo cận hợp, xác suất thứ hai không vượt quá $1000\,e^{-5.3^2/2} \approx 0.0008$. Ta không cần tính độc lập. (P1, Mục 1.4, 9.4 và 10.3.)
11. $Ug$ là một vectơ Gauss với ma trận hiệp phương sai $UU^\top = I$, nên nó có cùng phân phối với $g$. Hiệp phương sai là $\langle u, v\rangle$. Cặp hai biến này là một vectơ Gauss, nên hai biến độc lập khi và chỉ khi $u$ và $v$ trực giao. (P3, Mục 7.5.)
12. $B_t - B_s$ có phân phối chuẩn với kỳ vọng 0 và phương sai $|t - s|$, nên chuẩn của nó là $\sqrt{|t - s|}$. Các gia số của một chuyển động Brown trên các khoảng rời nhau là độc lập, và $B_{1/2} = B_{1/2} - B_0$. Vậy câu trả lời là có. (P3, Mục 13.2.)
13. Vì $Y$ độc lập với $X$ và có kỳ vọng 0 nên $\mathbb{E}[X + Y \mid X] = X$. Bất đẳng thức Jensen cho kỳ vọng có điều kiện cho $\varphi(X) \le \mathbb{E}[\varphi(X + Y) \mid X]$. Hãy lấy kỳ vọng của hai vế. (P3, Mục 9.3.)
14. $Z$ thay đổi không quá 1. Áp dụng bất đẳng thức của Azuma và Hoeffding cho các hàm của $n = 10^4$ biến độc lập, ta được cận trên $2e^{-400^2/(2 \cdot 10^4)} = 2e^{-8} \approx 0.0007$. (P3, Mục 10.8.)
15. Theo định lý giới hạn trung tâm, giới hạn là $\mathbb{E}[f(g)]$ với $g$ là một biến chuẩn tắc. Với $f(x) = x^2$, giá trị là $\mathbb{E}[S_n^2]/n = 1$ với mỗi $n$, và ta cũng có $\mathbb{E}[g^2] = 1$. Sự hội tụ theo phân phối chỉ nói về các hàm liên tục bị chặn. Với các hàm khác ta cần tính khả tích đều, và ở đây tính chất này đúng vì $\mathbb{E}[S_n^4]/n^2 \le 3$. (P3, Mục 2.4, 5.2 và 6.7.)
