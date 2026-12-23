---
title: "Bài tập"
source: content/C6-signal-processing/09-sparse-representations/exercises.md
source_hash: "b79fb517"
translator: agent
reviewed_by: ""
---

::: exercise exr:sprs-two-entries {level=1}
Tìm xấp xỉ tốt nhất của $x = (5, -1, 0, 3, 2)$ với hai thành phần khác không và sai số của nó. So sánh sai số với cận của @thm:sprs-stechkin.
:::

::: exercise exr:sprs-soft {level=1}
Áp dụng ngưỡng mềm ở mức $1$ cho $c = (3, -0.5, -2, 1.2)$. $\frac12 \lVert u - c \rVert^2 + \lVert u \rVert_1$ giảm bao nhiêu từ $u = c$ đến kết quả?
:::

::: exercise exr:sprs-three-vectors {level=1}
Ba vectơ đơn vị trong mặt phẳng đôi một tạo với nhau góc $120$ độ. Tìm độ kết hợp tương hỗ và spark của chúng. So sánh độ kết hợp với @eq:sprs-welch và spark với phần 3 của @thm:sprs-uniqueness.
:::

::: exercise exr:sprs-equality {level=2}
Cho $x$ có $2k$ thành phần có cùng độ lớn $a > 0$ và mọi thành phần khác bằng $0$. Chứng tỏ rằng @eq:sprs-stechkin là một đẳng thức với $k$ này. Nó là đẳng thức với những $x$ nào khác?
:::

::: exercise exr:sprs-vandermonde {level=2}
Cho $t_1, \dots, t_N$ là các số thực khác nhau từng đôi với $N > 3$, và cho $A$ là ma trận có các cột $(1, t_j, t_j^2)$. Tìm $\operatorname{spark}(A)$. Hãy tổng quát hóa cho các cột có $m$ thành phần.
:::

::: exercise exr:sprs-sum {level=2}
Hoàn thành chứng minh của @thm:sprs-uncertainty: suy ra $p + q \ge \frac2\mu$ từ $pq \ge \frac1{\mu^2}$. Khi nào cả hai bất đẳng thức đều là đẳng thức?
:::

::: exercise exr:sprs-two-steps {level=2}
Cho $A$ có các cột $(1,0,0)$, $(0,1,0)$, $(0,0,1)$ và $\frac13(2,1,2)$, và cho $y = (2, 1, 4)$. Thực hiện bằng tay hai bước của theo đuổi khớp trực giao. Các phần dư là gì?
:::

::: exercise exr:sprs-lp {level=2}
Viết @eq:sprs-lp ở dạng chuẩn của @def:lpsx-standard-form. Chứng tỏ rằng $x = u - v$ là một nghiệm của theo đuổi cơ sở với mỗi nghiệm $(u, v)$, và mỗi nghiệm của theo đuổi cơ sở đến từ một nghiệm như vậy. Vì sao có một nghiệm với nhiều nhất $m$ thành phần khác không?
:::

::: exercise exr:sprs-risk-limit {level=2}
Cho $R(\theta) = \mathbb{E}(S_\lambda(\theta + w) - \theta)^2$ với một biến chuẩn tắc $w$. Chứng tỏ rằng $R(\theta) \to 1 + \lambda^2$ khi $\theta \to \infty$. Điều này nói gì về cận @eq:sprs-risk-large?
:::

::: exercise exr:sprs-symmetry {level=2}
Cho $(D, X)$ là một nghiệm của @eq:sprs-learning có các phần tử thực, trong đó không có hai cột nào của $D$ bằng nhau hay đối nhau. Chứng tỏ rằng có ít nhất $2^N N!$ nghiệm. Số này là bao nhiêu với $N = 8$?
:::

::: exercise exr:sprs-welch {level=3}
Chứng minh @prop:sprs-welch theo kế hoạch đã nêu ở đó. Chứng tỏ rằng dấu bằng xảy ra khi và chỉ khi mọi số $|\langle a_i, a_j \rangle|$ với $i \ne j$ bằng nhau và $AA^* = \frac Nm I$.
:::

::: exercise exr:sprs-largest-noise {level=3}
Cho $w$ là một biến chuẩn tắc và $t > 0$. Chứng tỏ rằng $\mathbb{P}(w > t) \le \frac{1}{t\sqrt{2\pi}} e^{-t^2/2}$ bằng cách so sánh mật độ với $\frac st$ lần mật độ khi $s \ge t$. Sau đó chứng minh @prop:sprs-largest-noise.
:::

::: exercise exr:sprs-certificate {level=3}
Chứng minh @prop:sprs-dual-certificate. Sau đó cho một ví dụ mà trong đó $|\langle a_j, \nu \rangle| = 1$ với một $j \notin S$ và theo đuổi cơ sở có nhiều hơn một nghiệm.
:::

::: exercise exr:sprs-greedy-fails {level=3}
Cho $a_1 = (1, 0, 0)$, $a_2 = (0, 1, 0)$, $a_3 = \frac13(2, 2, 1)$, $a_4 = \frac13(1, -2, -2)$ và $y = a_1 + a_2$.

1. Thực hiện theo đuổi khớp trực giao cho đến khi phần dư là $0$. Nó trả về biểu diễn nào?
2. Tìm một chứng chỉ đối ngẫu cho $x = (1, 1, 0, 0)$, và kết luận rằng theo đuổi cơ sở trả về $x$.
:::

::: exercise exr:sprs-exact-recovery {level=4 source=tropp2004}
Cho các cột của $A_S$ độc lập tuyến tính, cho $A_S^+ = (A_S^* A_S)^{-1} A_S^*$, và giả sử
$$ \max_{j \notin S} \lVert A_S^+ a_j \rVert_1 < 1 . $$

1. Chứng tỏ rằng theo đuổi khớp trực giao tìm được mọi $x$ có giá $S$ trong $|S|$ bước.
2. Chứng tỏ rằng một $x$ như vậy là nghiệm duy nhất của theo đuổi cơ sở.
3. Chứng tỏ rằng điều kiện này đúng với mọi $S$ có $|S| < \frac12 (1 + \frac1\mu)$.
:::

::: exercise exr:sprs-donoho-elad {level=4 source=donohoelad2003}
Độ kết hợp chỉ thấy tích vô hướng lớn nhất. Với một từ điển có các tích vô hướng $g_{ij} = \langle a_i, a_j \rangle$, cho $M(k)$ là tổng lớn nhất của $k$ số $|g_{ij}|$ với cùng một $i$ và các $j \ne i$ khác nhau.

1. Giả sử $M(k) + M(k-1) < 1$. Chứng tỏ rằng mọi $x$ với $\lVert x \rVert_0 \le k$ là nghiệm duy nhất của theo đuổi cơ sở đối với $y = Ax$.
2. Suy ra @thm:sprs-basis-pursuit.
3. Donoho và Elad yêu cầu mỗi tổng của $k$ độ lớn trong một hàng nhỏ hơn $\frac12$. Chứng tỏ rằng điều này kéo theo điều kiện của phần 1.
:::

::: exercise exr:sprs-compute {level=2 compute=true}
Làm lại thí nghiệm của @fig:sprs-recovery với $k = 1, \dots, 30$. In ra tỉ lệ các vectơ mà theo đuổi khớp trực giao và theo đuổi cơ sở khôi phục được. Với $k$ nào thì mỗi tỉ lệ xuống dưới một nửa? Sau đó lấy các thành phần có độ lớn $1, \frac45, (\frac45)^2, \dots$, và so sánh.
:::

::: exercise exr:sprs-lean {level=2 lean=true}
Chứng minh trong Lean rằng $\big( \sum_{i=1}^n x_i \big)^2 \le n \sum_{i=1}^n x_i^2$ với các số thực. Chương này dùng bất đẳng thức đó ở đâu?
:::

::: lean exr:sprs-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao bản ghi âm một tiếng vỗ tay và bản ghi âm một cây sáo cần các cơ sở khác nhau, và một từ điển có thể phục vụ cả hai thế nào.
- Thảo luận với nhóm của bạn: "gần như mọi vectơ ngẫu nhiên đều được khôi phục" và "mọi vectơ đều được khôi phục" có ý nghĩa gì với một người dùng phương pháp? Bạn muốn có khẳng định nào cho một ảnh y khoa?
- Dạy cho ai đó bức tranh của @fig:sprs-balls. Khi nào quả cầu có đỉnh không cho một thành phần $0$?
- Dự án: lấy một bức ảnh chụp đen trắng, tính các hệ số Haar hai chiều, và giữ lại $1$, $5$ và $10$ phần trăm lớn nhất của chúng. Bạn thấy các sai số ở đâu trước tiên?
