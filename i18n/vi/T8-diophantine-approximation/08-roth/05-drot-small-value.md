---
title: "Các giá trị nhỏ tại những phân số tốt"
source: content/T8-diophantine-approximation/08-roth/05-drot-small-value.md
source_hash: "9f3085a9"
translator: agent
reviewed_by: ""
---

Bước 2 của kế hoạch so sánh hai cận cho một đạo hàm của $P$ tại một điểm hữu tỉ. Cận trên đến từ chỉ số tại $(\alpha, \dots, \alpha)$ và các phân số tốt, cận dưới đến từ mẫu số. Chứng minh của Liouville là trường hợp nhỏ nhất: $m = 1$ và $P = f$.

## Sự cân bằng của các bậc

Một hạng tử Taylor có các thừa số $\lvert\alpha - p_h/q_h\rvert^{j_h} < q_h^{-(2+\varepsilon)j_h}$. Nếu mọi $q_h^{d_h}$ xấp xỉ bằng cùng một số $Q$, thì một hạng tử có trọng số $w$ vào khoảng $Q^{-(2+\varepsilon)w}$. Khi đó mẫu số của một giá trị là $\prod_hq_h^{d_h}$, vào khoảng $Q^m$. Vì vậy, phải chọn các bậc sao cho
$$ d_1\log q_1 \approx d_2\log q_2 \approx \dots \approx d_m\log q_m . $$ {#eq:drot-balance}
@fig:drot-degrees vẽ các tích này thành những hình chữ nhật có diện tích xấp xỉ bằng nhau.

::: figure fig:drot-degrees {fig=t8-drot-degrees width=0.85}
Các hình chữ nhật có chiều rộng $\log q_h$ và chiều cao $d_h$ với $m = 4$. Các diện tích $d_h\log q_h$ bằng nhau, sai khác một thừa số không quá $1 + \eta$. Hình chữ nhật nét đứt có diện tích $(1 + \eta)d_1\log q_1$.
:::

## Mệnh đề

Ta cố định $\alpha$ như trước, với $c = 4(1 + H(f))$ từ @prop:drot-polynomial, và đặt $C_1 = 16c\max(1, \lvert\alpha\rvert)$. Số này chỉ phụ thuộc vào $\alpha$.

::: proposition prop:drot-index-at-fractions (Chỉ số tại những phân số tốt) {lean="none: for this chapter only"}
Cho $P \in \mathbb{Z}[x_1, \dots, x_m]$ có bậc không quá $d_h$ theo $x_h$, với $H(P) \leq c^{d_1+\dots+d_m}$ và chỉ số ít nhất $t$ tại $(\alpha, \dots, \alpha)$. Cho $\varepsilon > 0$ và $\eta > 0$. Cho $p_1/q_1, \dots, p_m/q_m$ là các phân số với các số nguyên $p_h$ và $q_h \geq 1$ sao cho

1. $\lvert\alpha - p_h/q_h\rvert < q_h^{-2-\varepsilon}$ với mỗi $h$;
2. $q_h \geq q_1$ và $q_1^{d_1} \leq q_h^{d_h} \leq q_1^{(1+\eta)d_1}$ với mỗi $h$;
3. $q_1^\eta \geq C_1$.

Khi đó chỉ số của $P$ tại $r = (p_1/q_1, \dots, p_m/q_m)$ với cùng các trọng số ít nhất là $t - \frac{m(1 + \eta)^2}{2 + \varepsilon}$.
:::

::: proof
Đặt $Q = q_1^{d_1}$ và $D = d_1 + \dots + d_m$. Giả thiết 3 cho $q_1 \geq C_1 > 1$, nên $Q > 1$. Cho $J$ có trọng số $w \leq t - \frac{m(1 + \eta)^2}{2 + \varepsilon}$. Ta chứng tỏ rằng $\partial_JP(r) = 0$. Khi đó mọi hệ số Taylor khác không tại $r$ có trọng số lớn hơn, và ta được điều phải chứng minh. Đặt $R = \partial_JP$.

*Các bậc.* Theo giả thiết 2, $d_h\log q_h \leq (1 + \eta)d_1\log q_1$ và $q_h \geq q_1$, nên $d_h \leq (1 + \eta)d_1$ và $D \leq m(1 + \eta)d_1$. Cùng với giả thiết 3,
$$ C_1^D \leq C_1^{m(1+\eta)d_1} \leq q_1^{\eta m(1+\eta)d_1} = Q^{\eta m(1+\eta)} . $$ {#eq:drot-c-power}

*Cận trên.* Khai triển $R$ tại $a = (\alpha, \dots, \alpha)$ theo @eq:drot-taylor:
$$ R(r) = \sum_I\partial_IR(a)\,\prod_{h=1}^m\Bigl(\frac{p_h}{q_h} - \alpha\Bigr)^{i_h} . $$
Tổng này chạy trên các điểm $I$ của hộp, và có không quá $N \leq 2^D$ điểm. Theo quy tắc 3 của @prop:drot-index-rules, $\operatorname{ind}R \geq t - w$, nên chỉ các $I$ có trọng số ít nhất $t - w$ cho một hạng tử khác không. Với những điểm này, theo giả thiết 1 và giả thiết 2,
$$ \prod_h\Bigl\lvert\frac{p_h}{q_h} - \alpha\Bigr\rvert^{i_h} < \prod_hq_h^{-(2+\varepsilon)i_h} \leq \prod_hQ^{-(2+\varepsilon)i_h/d_h} \leq Q^{-(2+\varepsilon)(t-w)} , $$
vì $q_h \geq Q^{1/d_h}$ và $t - w \geq 0$. Đa thức $\partial_IR = \partial_I\partial_JP$ có không quá $2^D$ đơn thức. Các hệ số của nó không quá $4^DH(P) \leq (4c)^D$, theo hệ quả thứ hai của @eq:drot-divided-monomial dùng hai lần. Mỗi đơn thức không quá $\max(1, \lvert\alpha\rvert)^D$ tại $a$. Vậy
$$ \lvert R(r)\rvert \leq 2^D \cdot 2^D(4c)^D\max(1, \lvert\alpha\rvert)^D\,Q^{-(2+\varepsilon)(t-w)} = C_1^DQ^{-(2+\varepsilon)(t-w)} . $$

*Cận dưới.* Đa thức $R$ có hệ số nguyên và có bậc không quá $d_h$ theo $x_h$. Vậy $q_1^{d_1}\cdots q_m^{d_m}R(r)$ là một số nguyên. Nếu $R(r) \neq 0$, thì $\lvert R(r)\rvert \geq \prod_hq_h^{-d_h} \geq Q^{-m(1+\eta)}$ theo giả thiết 2.

*So sánh.* Nếu $R(r) \neq 0$, thì có ít nhất một hạng tử của tổng Taylor khác $0$, nên cận trên là ngặt. Hai cận và @eq:drot-c-power cho $Q^{-m(1+\eta)} < Q^{\eta m(1+\eta) - (2+\varepsilon)(t-w)}$. Vì $Q > 1$, điều này nói rằng $(2 + \varepsilon)(t - w) < m(1 + \eta) + \eta m(1 + \eta) = m(1 + \eta)^2$, trái với cách chọn $w$. Vậy $R(r) = 0$.
:::

## Mệnh đề cho điều gì

Đặt đa thức phụ trợ vào mệnh đề này. Nếu $t = (\frac12 - \eta)m$, thì chỉ số tại $r$ ít nhất là
$$ m\Bigl(\frac12 - \eta - \frac{(1 + \eta)^2}{2 + \varepsilon}\Bigr) . $$ {#eq:drot-gamma}
Với $\eta$ nhỏ, biểu thức trong ngoặc vào khoảng $\frac12 - \frac1{2+\varepsilon} = \frac\varepsilon{2(2 + \varepsilon)} > 0$. Vậy chỉ số tại điểm hữu tỉ ít nhất bằng một bội dương cố định của $m$. Số mũ $2$ là chỗ biểu thức trong ngoặc đổi dấu. Một phân số có số mũ $\tau$ biến mỗi đơn vị của chỉ số thành một thừa số $Q^{-\tau}$. Chỉ số tại $(\alpha, \dots, \alpha)$ vào khoảng $\frac m2$, và cái giá của mẫu số là $Q^m$. Hai bên gặp nhau khi $\tau\frac m2 = m$, tức là $\tau = 2$.

::: check chk:drot-small-value
1. Lấy $m = 1$ và $P = f$. Vì sao $f(p/q) \neq 0$, và cận dưới trong chứng minh nói điều gì?
2. Cho $m = 3$, $q_1 = 10$, $d_1 = 12$. Những $d_2$ và $d_3$ nào thỏa mãn giả thiết 2 với $\eta = \frac16$ khi $q_2 = 10^4$ và $q_3 = 10^{12}$?
3. Tính biểu thức trong ngoặc của @eq:drot-gamma với $\varepsilon = 1$ và $\eta = \frac1{12}$.
:::
