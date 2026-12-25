---
title: "Bài tập"
source: content/T5-local-fields/04-complete-dvrs/exercises.md
source_hash: "34674f24"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcdv-teichmuller-seven {level=1}
Hãy tính đại diện Teichmüller $[3]$ trong $\mathbb{Z}_7$ modulo $7^3$, và ba chữ số đầu tiên của nó. $[3]^3$ bằng bao nhiêu?
:::

::: exercise exr:lcdv-ten {level=1}
Với mỗi $n \geq 0$, số mũ của $3$ trong $10^{3^n} - 1$ là bao nhiêu? Điều này nói gì về các chữ số của $\frac1{3^{n + 2}}$ trong hệ thập phân?
:::

::: exercise exr:lcdv-squares-five {level=1}
Hãy tìm một hệ đại diện của $\mathbb{Q}_5^\times$ modulo các bình phương. Các số $-1$, $3$, $30$ và $\frac{4}{45}$ nằm trong những lớp nào?
:::

::: exercise exr:lcdv-cubes-seven {level=1}
Chỉ số của nhóm các lập phương trong $\mathbb{Q}_7^\times$ là bao nhiêu? Hãy nêu các đại diện của mọi lớp.
:::

::: exercise exr:lcdv-log-two {level=2}
1. Hãy chứng tỏ rằng lôgarit của $\mathbb{Q}_2$ là một song ánh từ $1 + 4\mathbb{Z}_2$ lên $4\mathbb{Z}_2$.
2. Ảnh của $1 + 2\mathbb{Z}_2$ là gì, và nghịch ảnh của một điểm có bao nhiêu phần tử?
:::

::: exercise exr:lcdv-exp-p {level=2}
Hãy chứng tỏ rằng $\exp(p) \equiv 1 + p + \frac{p^2}2 \pmod{p^3}$ với mỗi số nguyên tố $p \geq 5$. Trong $\mathbb{Q}_3$, $\exp(3)$ bằng bao nhiêu modulo $27$?
:::

::: exercise exr:lcdv-roots-of-unity {level=2}
Hãy tìm mọi căn của đơn vị trong $\mathbb{Q}_2$ và trong $\mathbb{Q}_3$. Với những số nguyên tố $p$ và $l$ nào thì $\mathbb{Q}_p$ chứa một phần tử có cấp $l$ trong $\mathbb{Q}_p^\times$?
:::

::: exercise exr:lcdv-teichmuller-sum {level=2}
Cho $K$ là một trường địa phương có đặc số $0$ với $p$ lẻ, và cho $a, b \in k$ sao cho $a$, $b$ và $a + b$ đều khác $0$.

1. Hãy chứng tỏ rằng $[-a] = -[a]$, và rằng $[1] + [2] \neq [3]$ trong $\mathbb{Z}_5$.
2. Hãy chứng tỏ rằng $[1] + [2] = [3]$ trong $\mathbb{Z}_7$.
3. Hãy chứng tỏ rằng $[a] + [b] = [a + b]$ khi và chỉ khi $b/a$ có cấp $3$ trong $k^\times$. Hãy so sánh các giá trị tuyệt đối phức.
:::

::: exercise exr:lcdv-binomial {level=2}
Cho $u \in U_K^{(1)}$ với $k$ có đặc số $p$, và cho $a \in \mathbb{Z}_p$. Đặt $\binom an = \frac{a(a - 1) \cdots (a - n + 1)}{n!}$.

1. Hãy chứng tỏ rằng $\binom an \in \mathbb{Z}_p$ và $u^a = \sum_{n \geq 0} \binom an(u - 1)^n$.
2. Hãy tính $6^{1/2}$ trong $\mathbb{Z}_5$ modulo $125$ bằng chuỗi này, và kiểm tra kết quả.
:::

::: exercise exr:lcdv-finite-index {level=2}
Cho $K$ là một trường địa phương có đặc số $0$. Hãy chứng tỏ rằng mỗi nhóm con có chỉ số hữu hạn trong $U_K$ là mở, và rằng điều tương tự đúng với $K^\times$.
:::

::: exercise exr:lcdv-finite-index-p {level=3}
Cho $K = \mathbb{F}_q((t))$. Hãy chứng tỏ rằng $U_K^{(1)}$ có một nhóm con có chỉ số $p$ mà không mở. Hãy dùng đại số tuyến tính trên $\mathbb{F}_p$ cho thương theo các lũy thừa bậc $p$.
:::

::: exercise exr:lcdv-iwasawa-log {level=3}
Cho $K$ là một trường địa phương có đặc số $0$, và cho $\lambda \in K$.

1. Hãy chứng tỏ rằng có đúng một đồng cấu $\log_\lambda: K^\times \to K$ trùng với lôgarit trên $U_K^{(1)}$ và có $\log_\lambda(p) = \lambda$.
2. Hãy tìm hạt nhân của $\log_0$.
3. Hãy tính $\log_0(10)$ trong $\mathbb{Q}_5$ modulo $25$.
:::

::: exercise exr:lcdv-degree-p {level=3}
Cho $p$ là một số nguyên tố lẻ, và cho $\alpha$ và $\beta$ là các phần tử của một mở rộng của $\mathbb{Q}_p$ với $\alpha^p = 1 + p$ và $\beta^p = p$.

1. Hãy chứng tỏ rằng $\mathbb{Q}_p(\alpha)$ và $\mathbb{Q}_p(\beta)$ có bậc $p$ trên $\mathbb{Q}_p$.
2. Hãy chứng tỏ rằng hai trường này không đẳng cấu trên $\mathbb{Q}_p$. Hãy thêm vào các căn bậc $p$ của đơn vị, dùng lý thuyết Kummer, rồi lấy chuẩn.
:::

::: exercise exr:lcdv-gaussian-units {level=3}
Cho $K = \mathbb{Q}_2(i)$ với phần tử đơn trị hóa $\pi = 1 + i$.

1. Hãy chứng tỏ rằng $U_K = U_K^{(1)} \cong \mathbb{Z}/4 \times \mathbb{Z}_2^2$.
2. Hãy chứng tỏ rằng nhóm các bình phương của các phần tử khả nghịch có chỉ số $8$ trong $U_K$, và rằng $U_K^{(5)}$ gồm toàn các bình phương.
3. Hãy chứng tỏ rằng mỗi phần tử khả nghịch là $i^a(2 + i)^b5^c$ với đúng một $a \in \mathbb{Z}/4$ và đúng một cặp $b, c \in \mathbb{Z}_2$.
:::

::: exercise exr:lcdv-other-coefficient-field {level=3}
1. Cho $k = \mathbb{Q}(s)$ với một biến $s$. Hãy tìm một trường hệ số của $k[[t]]$ khác với trường các chuỗi hằng.
2. Cho $k$ là đại số trên $\mathbb{Q}$. Hãy chứng tỏ rằng $k[[t]]$ chỉ có một trường hệ số.
:::

::: exercise exr:lcdv-leopoldt {level=4 source=washington1997}
Cho $F$ là một trường số bậc hai thực, $E$ là nhóm các phần tử khả nghịch của vành các số nguyên của nó, và $p$ là một số nguyên tố. Gọi $E_1 \subseteq E$ là nhóm con gồm các phần tử khả nghịch nằm trong $U_v^{(1)} = U_{F_v}^{(1)}$ với mỗi chỗ $v$ của $F$ nằm trên $p$. Giả thuyết Leopoldt cho $F$ và $p$ nói rằng bao đóng của $E_1$ trong $\mathbb{Z}_p$-môđun $\prod_{v \mid p} U_v^{(1)}$ có hạng trên $\mathbb{Z}_p$ bằng hạng của $E$ trên $\mathbb{Z}$.

1. Hãy chứng tỏ rằng $E_1$ có chỉ số hữu hạn trong $E$.
2. Cho $\varepsilon \in E_1$ với $\varepsilon \neq \pm1$. Hãy chứng tỏ rằng $\log\varepsilon \neq 0$ trong $F_v$, và chứng minh giả thuyết trong trường hợp này.
3. Đối với một trường số có $E$ hạng $2$, bạn sẽ phải chứng minh khẳng định nào về $\varepsilon_1, \varepsilon_2 \in E_1$? Vì sao lập luận của phần 2 không cho ta khẳng định đó?
:::

::: exercise exr:lcdv-compute-index {level=2 compute=true}
Hãy lập một bảng chỉ số của nhóm các lũy thừa bậc $m$ trong $K^\times$ với $m = 2, \dots, 6$ và với mười trường
$$ \mathbb{Q}_2 , \; \mathbb{Q}_3 , \; \mathbb{Q}_5 , \; \mathbb{Q}_7 , \; \mathbb{Q}_2(i) , \; \mathbb{Q}_2(\sqrt5) , \; \mathbb{Q}_3(\sqrt{-3}) , \; \mathbb{Q}_3(\sqrt3) , \; \mathbb{F}_4((t)) , \; \mathbb{F}_9((t)) . $$
Bạn cần những dữ liệu nào của $K$? Hãy kiểm tra các hàng của $\mathbb{Q}_p$ bằng cách đếm các lũy thừa modulo $p^N$. $N$ phải lớn đến mức nào?
:::

::: exercise exr:lcdv-lean-dvr {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng mỗi `x : ℤ_[p]` khác không có dạng `u * p ^ n` với một phần tử khả nghịch `u`, và suy ra rằng `ℤ_[p]` là một vành định giá rời rạc. Hãy dùng `PadicInt.unitCoeff_spec` và `IsDiscreteValuationRing.ofHasUnitMulPowIrreducibleFactorization`.
:::

::: lean exr:lcdv-lean-dvr
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao đẳng thức $\log(-1) = 0$ trong $\mathbb{Q}_2$ cho một khẳng định về các phân số thông thường. Hãy kiểm tra khẳng định đó với mười tổng riêng đầu tiên.
- Các trường $\mathbb{Q}_p$ và $\mathbb{F}_p((t))$ có cùng cây của các đĩa. Hãy nêu ba điểm khác nhau mà bạn thấy được trong nhóm các phần tử khả nghịch.
- Bạn sẽ chọn những chữ số nào của $\mathbb{Z}_p$ cho máy tính, và những chữ số nào cho một chứng minh? Mỗi cách chọn làm cho việc gì trở nên dễ?
- Dự án: hãy vẽ ánh xạ $u \mapsto u^p$ trên các phần tử khả nghịch của $\mathbb{Z}_p$ modulo $p^4$ thành một đồ thị có mũi tên, với $p = 2, 3, 5$. Bạn thấy các căn của đơn vị, các mức và chỉ số của nhóm các lũy thừa bậc $p$ ở đâu trong đồ thị?
