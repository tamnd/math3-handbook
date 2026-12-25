---
title: "Bài tập"
source: content/T5-local-fields/10-positive-characteristic/exercises.md
source_hash: "75004aec"
translator: agent
reviewed_by: ""
---

::: exercise exr:lpos-reduce {level=1}
Hãy tìm dạng rút gọn của $t^{-4} + t^{-2} + t$ trên $\mathbb{F}_2((t))$. Sau đó hãy tìm mọi nghiệm của $y^2 + y = t^{-4} + t^{-2} + t$ trong trường này.
:::

::: exercise exr:lpos-splitting {level=1}
Những chỗ bậc $1$ nào của $\mathbb{F}_5(t)$ phân rã trong mở rộng sinh bởi $\sqrt{t^2 + 2}$, và những chỗ nào trơ hoặc phân nhánh? Từ câu trả lời, hãy tính $L(u, t^2 + 2)$.
:::

::: exercise exr:lpos-symbol {level=1}
Hãy tính $\left(\frac{t^2 + 1}{t^2 + t + 2}\right)$ trên $\mathbb{F}_3$ bằng hai cách: dùng @cor:lpos-jacobi, và tính trong trường có chín phần tử.
:::

::: exercise exr:lpos-ct2 {level=1}
Hãy tính $C_{t^2}(x)$ và $C_{t^3}(x)$ với mỗi $q$. Với $q = 2$, hãy tìm $C_{t^3 + t + 1}(x)$, và kiểm tra rằng các hệ số ở giữa chia hết cho $t^3 + t + 1$.
:::

::: exercise exr:lpos-count {level=2}
Cho $K = \mathbb{F}_2((t))$ và $m \geq 1$.

1. Trong $\bar K$, có bao nhiêu mở rộng tách được bậc $2$ của $K$ không phân nhánh hoặc có điểm nhảy không vượt quá $m$?
2. Có bao nhiêu mở rộng có điểm nhảy đúng bằng $m$?
3. Hãy kiểm tra công thức khối lượng Serre (@thm:lunr-mass) với $n = 2$. Ở đây tổng có vô hạn số hạng.
:::

::: exercise exr:lpos-two-types {level=2}
Cho $K = \mathbb{F}_p((t))$, cho $\Pi$ là một nghiệm của $x^p - t$, và cho $y$ là một nghiệm của $x^p - x - t^{-1}$. Hãy chứng tỏ rằng $K(\Pi)$ và $K(y)$ phân nhánh hoàn toàn và có bậc $p$. Với mỗi trường này, hãy tìm số tự đẳng cấu trên $K$, ảnh của vết, và một chuỗi lũy thừa biểu diễn $t$ theo một phần tử đơn trị hóa. Hai trường này có đẳng cấu với nhau không? Chúng có đẳng cấu trên $K$ không?
:::

::: exercise exr:lpos-minus-one {level=2}
Với một trường địa phương $K$, gọi $s$ là số nhỏ nhất các bình phương trong $K$ có tổng bằng $-1$. Hãy tìm $s$ trong các trường hợp sau.

1. Trường $K$ có đặc số $2$.
2. Trường thặng dư của $K$ có $q$ phần tử, và $q$ lẻ.
3. Trường $K = \mathbb{Q}_2$. Gợi ý: có nghiệm nguyên thủy nào của $x^2 + y^2 + z^2 + w^2$ modulo $8$ không?
4. Trường $K = \mathbb{Q}_2(\zeta_3)$.
:::

::: exercise exr:lpos-l-small {level=2}
Cho $q$ lẻ, và cho $g \in \mathbb{F}_q[t]$ là một đa thức không có nhân tử bình phương với hệ số cao nhất $c$. Hãy tính $L(u, g)$ với mọi $g$ bậc $1$ và với mọi $g$ bậc $2$. Nếu $g$ có bậc $2$ thì $y^2 = g(x)$ có bao nhiêu nghiệm trong $\mathbb{F}_q^2$?
:::

::: exercise exr:lpos-carlitz-infinity {level=2}
Cho $P = t$ và cho $\lambda \neq 0$ thuộc $\Lambda_P$. Hãy mô tả $F(\lambda)$ như một mở rộng sinh bởi một căn. Hãy chứng tỏ rằng nó phân nhánh hoàn toàn tại $t$ và tại $\infty$, và sự phân nhánh tại $\infty$ là hiền. Đối với $\mathbb{Q}(\zeta_p)$, ta được nhóm nào tại chỗ thực của $\mathbb{Q}$?
:::

::: exercise exr:lpos-warning {level=2}
1. Cho $N(x_1, \dots, x_d)$ là chuẩn của $x_1\omega_1 + \dots + x_d\omega_d$, trong đó $\omega_1, \dots, \omega_d$ là một cơ sở của $\mathbb{F}_{q^d}$ trên $\mathbb{F}_q$. Hãy chứng tỏ rằng $N$ là một dạng bậc $d$ chỉ có nghiệm tầm thường trong $\mathbb{F}_q^d$.
2. Cho $c \in \mathbb{F}_q^\times$. Đa thức $N(x) - c$ có bao nhiêu nghiệm trong $\mathbb{F}_q^d$? Số này có chia hết cho $p$ không?
3. Với các bậc $d_1, \dots, d_m$ cho trước, hãy tìm các dạng có $d_1 + \dots + d_m$ biến mà nghiệm chung duy nhất là nghiệm tầm thường.
:::

::: exercise exr:lpos-frobenius {level=3}
Cho $P$ và $Q$ là hai đa thức bất khả quy monic khác nhau, $M = F(\Lambda_P)$, và $w$ là một chỗ của $M$ nằm trên $Q$ có trường thặng dư $\ell$.

1. Hãy chứng tỏ rằng các phần tử khác nhau của $\Lambda_P$ có các lớp khác nhau trong $\ell$.
2. Có một tự đẳng cấu $\varphi$ của $M/F$ biến $w$ thành chính nó và tác động lên $\ell$ bởi $x \mapsto x^{\lvert Q \rvert}$. Hãy chứng tỏ rằng $\varphi = \sigma_Q$, tức là $\varphi(\lambda) = C_Q(\lambda)$.
3. Hãy chứng tỏ rằng bậc thặng dư $f$ của $w$ là cấp của $Q$ trong $(A/P)^\times$. Với những $Q$ nào thì mọi chỗ nằm trên $Q$ đều có $f = 1$?
:::

::: exercise exr:lpos-reciprocity-again {level=3}
Cho $q$ lẻ, cho $P$ và $Q$ là hai đa thức bất khả quy monic khác nhau, $d = \deg P$ và $0 \neq \lambda \in \Lambda_P$. Gọi $w$ là tích của các $C_b(\lambda)$ trên mọi đa thức monic $b \in A$ với $\deg b < d$.

1. Hãy chứng tỏ rằng $w^{q - 1} = (-1)^dP$. Từ đó suy ra $M = F(\Lambda_P)$ chứa một căn bậc hai của $P^* = (-1)^dP$.
2. Hãy chứng tỏ rằng $\sigma_b(\sqrt{P^*}) = \left(\frac bP\right)\sqrt{P^*}$ với mỗi $b \in A$ không chia hết cho $P$. Gợi ý: một nhóm cyclic cấp chẵn chỉ có một đồng cấu toàn ánh lên $\{\pm1\}$.
3. Dùng @exr:lpos-frobenius, hãy chứng tỏ $\left(\frac QP\right) = \left(\frac{P^*}Q\right)$, và suy ra @thm:lpos-reciprocity.
:::

::: exercise exr:lpos-power-classes {level=3}
Cho $K = \mathbb{F}_q((t))$.

1. Hãy chứng tỏ rằng nhóm $K^\times/K^{\times p}$ là vô hạn. Gợi ý: xét $1 + t^m$ với $p \nmid m$.
2. Cho $L$ và $M$ là hai mở rộng cyclic bậc $p$ của $K$ với các điểm nhảy khác nhau $m \geq 1$ và $n \geq 1$. Hãy chứng tỏ rằng $N_{L/K}(L^\times) \neq N_{M/K}(M^\times)$.
3. Hãy kết luận rằng có vô số nhóm con chỉ số $p$ của $K^\times$ là nhóm chuẩn. Nhóm $\mathbb{Q}_p^\times$ có bao nhiêu nhóm con chỉ số $p$?
:::

::: exercise exr:lpos-global-lang {level=3}
1. Hãy chứng tỏ rằng $F = \mathbb{F}_q(t)$ là một trường $C_2$. Gợi ý: lấy các đa thức có bậc không vượt quá $N$ như trong chứng minh của @thm:lpos-lang. Bây giờ dạng đã cho có một nghiệm chính xác không tầm thường khi $N$ đủ lớn.
2. Hãy suy ra @thm:lpos-lang từ phần 1, bằng cách xấp xỉ các hệ số và dùng @prop:lhen-compactness.
3. Hãy nêu một dạng bậc $2$ có bốn biến trên $\mathbb{F}_3(t)$ chỉ có nghiệm tầm thường.
:::

::: exercise exr:lpos-nine {level=3}
1. Cho $L$ là mở rộng không phân nhánh bậc $3$ của $\mathbb{Q}_p$, với cơ sở $1, \theta, \theta^2$ của $\mathcal{O}_L$. Cho $N(x_1, x_2, x_3)$ là chuẩn của $x_1 + x_2\theta + x_3\theta^2$. Từ $N$, hãy xây dựng một dạng bậc ba có chín biến chỉ có nghiệm tầm thường trong $\mathbb{Q}_p$.
2. Hãy tính $N$ với $p = 2$ và một nghiệm $\theta$ của $x^3 + x + 1$.
3. Hãy tổng quát hóa phần 1 cho một dạng bậc $d$ có $d^2$ biến trên một trường địa phương bất kỳ.
:::

::: exercise exr:lpos-weil-cubic {level=4 source=rosen2002}
Cho $q$ lẻ, và cho $g \in \mathbb{F}_q[t]$ là một đa thức monic bậc $3$ không có nhân tử bình phương. Ta viết $L(u, g) = 1 + a_1u + a_2u^2 = (1 - \alpha u)(1 - \beta u)$ với $\alpha, \beta \in \mathbb{C}$.

1. Hãy chứng tỏ rằng $a_1$ là tổng của $\chi(g(x))$ trên $x \in \mathbb{F}_q$.
2. Cho $e : \mathbb{F}_q \to \mathbb{C}^\times$ là một đồng cấu không tầm thường của nhóm cộng. Với $b \in A$, gọi $c_2(b)$ là hệ số của $t^2$ trong phần dư của $b$ modulo $g$. Xét tổng $G$ của $\left(\frac bg\right)e(c_2(b))$ trên mọi lớp $b$ modulo $g$. Hãy chứng tỏ rằng $\lvert G \rvert = q^{3/2}$ và $\lvert G \rvert = \sqrt q\,\lvert a_2 \rvert$. Vậy $\lvert \alpha\beta \rvert = q$.
3. Cho $k \geq 1$. Hãy chứng tỏ rằng khi xem $g$ là một đa thức trên $\mathbb{F}_{q^k}$, hàm L của nó là $(1 - \alpha^ku)(1 - \beta^ku)$.
4. Giả sử có một hằng số $C$ sao cho với mỗi $k \geq 1$, số cặp $(x, y)$ trong $\mathbb{F}_{q^k}$ thỏa mãn $y^2 = g(x)$ chênh lệch so với $q^k$ không quá $Cq^{k/2}$. Hãy chứng tỏ rằng $\lvert \alpha \rvert = \lvert \beta \rvert = \sqrt q$, và ta có thể lấy $C = 2$.
:::

::: exercise exr:lpos-compute-l {level=2 compute=true}
1. Hãy tính $L(u, g)$ với mọi đa thức monic $g$ bậc $3$ không có nhân tử bình phương trên $\mathbb{F}_7$. Mỗi giá trị $a_1$ xuất hiện bao nhiêu lần? Cận Weil có đạt được không?
2. Hãy làm tương tự với bậc $5$ trên $\mathbb{F}_3$. Giữa các hệ số $a_1, a_2, a_3, a_4$ có những hệ thức nào? Chúng có ý nghĩa gì đối với các nghiệm?
:::

::: exercise exr:lpos-lean {level=2 lean=true}
Trong Lean, hãy chứng minh rằng một dạng bậc $d \geq 1$ có nhiều hơn $d$ biến trên một trường hữu hạn có một nghiệm không tầm thường. Mathlib có định lý Chevalley-Warning với tên `char_dvd_card_solutions`.
:::

::: lean exr:lpos-lean
:::

## Thảo luận

1. *Cột nào là hình mẫu?* Nhiều định lý được tìm ra cho các số trước, rồi mới cho các đa thức, và một số thì ngược lại. Hãy xét luật thuận nghịch, giả thuyết Riemann và giả thuyết Artin. Chứng minh đầu tiên nằm ở cột nào, và cột kia học được gì từ đó?
2. *Đếm để chứng minh.* Chứng minh của định lý Lang đếm số ẩn và số phương trình. Trước đây, trong bộ sách này, bạn đã gặp một chứng minh như vậy ở đâu? Nó có thể chứng tỏ điều gì, và không bao giờ có thể chứng tỏ điều gì?
3. *Số nguyên tố gây trở ngại.* Giả thuyết Artin sai với $d = 4$ và $p = 2$, nhưng nó đúng với hầu hết $p$. Vậy giả thuyết này là sai hay gần như đúng? Ngày nay bạn sẽ phát biểu nó như thế nào?
4. *Dạy lại.* Trong năm phút, hãy giải thích vì sao dạng Terjanian không có nghiệm không tầm thường nào. Người nghe chỉ biết các số dư modulo $4$ và modulo $16$.
5. *Một dự án nhỏ.* Hãy viết một chương trình quyết định xem một dạng toàn phương bốn biến trên $\mathbb{F}_3[t]$ với các hệ số nhỏ có một nghiệm không tầm thường bậc nhỏ hay không. Lấy các dạng ngẫu nhiên, và vẽ xem tỉ lệ các dạng có nghiệm phụ thuộc vào bậc mà bạn cho phép như thế nào.
