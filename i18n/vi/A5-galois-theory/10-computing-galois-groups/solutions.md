---
title: Lời giải
source: content/A5-galois-theory/10-computing-galois-groups/solutions.md
source_hash: "e39f1496"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cgal-discriminant
1. Ở đây $p = -4$ và $q = 1$, nên $\Delta = -4(-4)^3 - 27 = 256 - 27 = 229$. Nó dương, nên đa thức bậc ba có ba nghiệm thực.
2. Từ các nghiệm, $\delta = i - (-i) = 2i$ và $\Delta = \delta^2 = -4$. Từ công thức, $b^2 - 4ac = 0 - 4 = -4$.
3. Ở đây $n = 4$, nên dấu là $(-1)^6 = 1$, và $a = 1$. Tích các nghiệm là $d = -2$, nên $\prod f'(\alpha_i) = 4^4(-2)^3 = -2048$. Số này âm, nên nó không phải là một bình phương trong $\mathbb{Q}$, và $\operatorname{Gal}(f)$ không nằm trong $A_4$ theo @thm:cgal-discriminant-square.
:::

::: answer chk:cgal-cubics
1. Các nghiệm hữu tỉ khả dĩ duy nhất là $\pm 1$, và $f(1) = -3$, $f(-1) = 1$. Vậy đa thức bậc ba bất khả quy. Biệt thức của nó là $-4(-3)^3 - 27 = 81 = 9^2$, nên nhóm là $A_3$ theo @thm:cgal-cubic.
2. Đa thức bậc ba vẫn bất khả quy trên $K = \mathbb{Q}(\sqrt{-3})$: một nghiệm nằm trong $K$ sẽ có bậc không quá 2 trên $\mathbb{Q}$, nhưng $\sqrt[3]{2}$ có bậc 3. Biệt thức $-108 = (6\sqrt{-3})^2$ của nó là một bình phương trong $K$. Vậy nhóm trên $K$ là $A_3$.
3. Không. Nhóm $A_3$ cần $\Delta$ là một bình phương trong $\mathbb{Q}$, và bình phương của các số hữu tỉ không âm.
:::

::: answer chk:cgal-quartics
1. Ở đây $a = c = 0$, $b = 4$ và $d = 2$, nên $R = x^3 - 4x^2 - 8x + 32 = (x - 4)(x^2 - 8)$ và $\Delta = \Delta(R) = (4 - 2\sqrt2)^2(4 + 2\sqrt2)^2(4\sqrt2)^2 = 64 \cdot 32 = 2048$ theo @thm:cgal-quartic. Đa thức bậc bốn bất khả quy theo Eisenstein tại 2. Đa thức bậc ba $R$ có đúng một nghiệm hữu tỉ $t = 4$. Khi đó $t^2 - 4d = 8$ và $8 \cdot 2048 = 128^2$, và $a^2 - 4(b - t) = 0$. Cả hai đều tốt, nên $G = C_4$ theo @prop:cgal-c4-d4.
2. Các nghiệm là $\pm\beta, \pm\gamma$ với $\beta^2 + \gamma^2 = -b$. Ghép cặp $\beta$ với $-\beta$ cho $\theta = -\beta^2 - \gamma^2 = b$, một nghiệm của $R$ trong $K$. Vậy $R$ có một nghiệm trong $K$, và @thm:cgal-quartic đặt $G$ vào trong $V_4$ hoặc một liên hợp của $D_4$.
3. Năm nhóm con bắc cầu là $S_4$, $A_4$, $D_4$, $C_4$ và $V_4$, sai khác liên hợp. Một 4-chu trình là lẻ, nên $D_4$ và $C_4$ không nằm trong $A_4$. Các nhóm nằm trong $A_4$ là $A_4$ và $V_4$.
:::

::: answer chk:cgal-reduction
1. Modulo 11, $x^3 - 2 = (x + 4)(x^2 - 4x + 5)$, với nhân tử bậc hai bất khả quy. Mẫu là $1\,2$, và hoán vị Frobenius là một chuyển vị. Modulo 13 đa thức bậc ba bất khả quy, vì 2 không phải là một lập phương modulo 13. Mẫu là $3$, và hoán vị Frobenius là một 3-chu trình. Cả hai đều nằm trong $S_3$, nhóm của $x^3 - 2$.
2. Một số nguyên tố $p \geq 5$ không chia hết $\Delta$. Theo @thm:cgal-dedekind, mẫu là kiểu chu trình của một phần tử của $V_4$, nên nó là $1\,1\,1\,1$ hoặc $2\,2$. Không mẫu nào là mẫu $4$, nên $f$ khả quy modulo $p$.
3. Nhóm $C_4$ gồm phần tử đơn vị, hai 4-chu trình và một tích hai chuyển vị. Vậy các mẫu là $1\,1\,1\,1$, $4$ và $2\,2$. Các mẫu $1\,1\,2$ và $1\,3$ không bao giờ xuất hiện.
:::

::: answer chk:cgal-chebotarev
1. Nhóm của $x^4 + 1$ là $V_4$, nên mật độ là $1/4$ theo @cor:cgal-frobenius-density. Đa thức bậc bốn tách hoàn toàn modulo một số lẻ $p$ đúng khi $\mathbb{F}_p$ chứa một nghiệm của $x^4 + 1$, một căn nguyên thủy bậc 8 của đơn vị. Điều đó xảy ra khi $8 \mid p - 1$, nên các số nguyên tố đó là những số có $p \equiv 1 \pmod 8$.
2. Nhóm $A_3$ có phần tử đơn vị và hai 3-chu trình. Vậy mẫu $1\,1\,1$ có mật độ $1/3$, mẫu $3$ có mật độ $2/3$, và mẫu $1\,2$ không bao giờ xuất hiện.
3. Theo @thm:cgal-dedekind, $G$ chứa một 3-chu trình và một 4-chu trình. Vậy $12$ chia hết $\lvert G\rvert$, và $G$ chứa một hoán vị lẻ. Nhóm con duy nhất như vậy của $S_4$ là $S_4$.
:::

::: answer chk:cgal-resolvents
1. Một hoán vị giữ cố định $x_1 + x_2$ đúng khi nó biến $\{1, 2\}$ thành chính nó. Vậy nhóm con ổn định là $\langle (12), (34) \rangle$, cấp 4, và $R_F$ có bậc $24/4 = 6$. Các nghiệm của nó là sáu tổng $\alpha_i + \alpha_j$.
2. Không. Theo @prop:cgal-resolvent-root, một nghiệm hữu tỉ đơn sẽ đặt $G$ vào trong một liên hợp của $\langle (12), (34) \rangle$. Nhóm đó giữ một cặp chỉ số đi cùng nhau, nên nó không bắc cầu. Nhưng nhóm của một đa thức bậc bốn bất khả quy thì bắc cầu.
3. 4-chu trình $k \mapsto 2k$ nằm trong $F_{20}$ và là lẻ. Vậy $F_{20} \not\subseteq A_5$, và $F_{20} \cap A_5$ có chỉ số 2 trong $F_{20}$, nên có cấp 10. Nó chứa năm phép tịnh tiến và năm ánh xạ $k \mapsto -k + b$. Mỗi ánh xạ này giữ cố định một điểm và đổi chỗ hai cặp, nên nó chẵn. Mười ánh xạ này là các phép đối xứng của ngũ giác, nhóm $D_5$.
:::

::: answer chk:cgal-inverse
1. Ở đây $A = C_5$, nên $r = 1$ và $n_1 = 5$. Số nguyên tố nhỏ nhất $p \equiv 1 \pmod 5$ là $p = 11$. Chứng minh dùng $\mathbb{Q}(\zeta_{11})$, với nhóm $(\mathbb{Z}/11)^\times \cong C_{10}$, và lấy $E$ là trường cố định của nhóm con cấp 2 của nó. Trường đó là $\mathbb{Q}(\zeta_{11} + \zeta_{11}^{-1})$, bậc 5.
2. Với $p_1 = p_2 = p$, nhóm sẽ là $(\mathbb{Z}/p)^\times$ hoặc $(\mathbb{Z}/p^2)^\times$, là nhóm cyclic với một số nguyên tố lẻ $p$. Một thương của một nhóm cyclic là cyclic, nên $C_2 \times C_2$ không phải là một thương. Chứng minh cần tích của hai nhóm, mà các số nguyên tố phân biệt cho ta qua @prop:rcrt-units-product.
3. Có. Nó đến từ đa thức tổng quát bậc bốn $x^4 - t_1x^3 + t_2x^2 - t_3x + t_4$ tại $t = (0, 0, 0, 1)$, và nhóm của nó là $V_4$. Điều này không mâu thuẫn. Định lý của Hilbert nói rằng nhóm vẫn là $S_4$ với nhiều phép đặc biệt hóa, không phải với tất cả.
:::

## Bài tập

::: solution exr:cgal-x3-9x-9
Nó bất khả quy theo Eisenstein tại 3. Ở đây $p = -9$ và $q = 9$, nên $\Delta = -4(-729) - 27 \cdot 81 = 2916 - 2187 = 729 = 27^2$. Vậy nhóm là $A_3$ theo @thm:cgal-cubic. Vì $\Delta > 0$, cả ba nghiệm đều thực.
:::

::: solution exr:cgal-x3-3x-3
Ở đây $p = -3$ và $q = 3$, nên $\Delta = 108 - 243 = -135 = -15 \cdot 3^2$. Đa thức bậc ba bất khả quy theo Eisenstein tại 3. Biệt thức không phải là một bình phương, nên nhóm trên $\mathbb{Q}$ là $S_3$. Vì $\Delta < 0$ nên có một nghiệm thực.

Trên $K = \mathbb{Q}(\sqrt{-15})$ đa thức bậc ba vẫn bất khả quy, vì một nghiệm nằm trong $K$ sẽ có bậc không quá 2 trên $\mathbb{Q}$. Bây giờ $\Delta = (3\sqrt{-15})^2$ là một bình phương trong $K$, nên nhóm trên $K$ là $A_3$.
:::

::: solution exr:cgal-x3-2-patterns
Modulo 17 đa thức bậc ba là $(x - 8)(x^2 + 8x - 4)$, vì $8^3 = 512 = 30 \cdot 17 + 2$ và nhân tử bậc hai không có nghiệm. Mẫu là $1\,2$, một chuyển vị. Modulo 19 đa thức bậc ba bất khả quy, vì 2 không phải là một lập phương modulo 19, nên mẫu là $3$, một 3-chu trình. Modulo 43 nó có ba nghiệm $-9$, $-11$ và $20$, nên mẫu là $1\,1\,1$, phần tử đơn vị. Cả ba kiểu chu trình đều xuất hiện trong $S_3$.
:::

::: solution exr:cgal-x4-plus-3
Ở đây $a = b = c = 0$ và $d = 3$. Công thức cho $R = x^3 - 12x = x(x^2 - 12)$, với đúng một nghiệm hữu tỉ $t = 0$. Biệt thức là $256 \cdot 27 = 6912 = 2^8 \cdot 3^3$, không phải là một bình phương. Đa thức bậc bốn bất khả quy theo Eisenstein tại 3.

Vậy ta ở bước 6 của @alg:cgal-quartic. Ở đây $a^2 - 4(b - t) = 0$ là tốt, nhưng $t^2 - 4d = -12$ không phải là một bình phương, và $-12 \cdot 6912 < 0$ cũng không phải là một bình phương. Vậy $G = D_4$.
:::

::: solution exr:cgal-x4-5x-5
Nó bất khả quy theo Eisenstein tại 5. Ở đây $a = b = 0$, $c = d = 5$, nên $R = x^3 - 20x - 25 = (x - 5)(x^2 + 5x + 5)$. Nhân tử bậc hai có biệt thức 5, nên $t = 5$ là nghiệm hữu tỉ duy nhất. Biệt thức $5^3 \cdot 11^2$ không phải là một bình phương.

Khi đó $t^2 - 4d = 5$ và $a^2 - 4(b - t) = 20$. Ở đây $5\Delta = (5^2 \cdot 11)^2$ và $20\Delta = (2 \cdot 5^2 \cdot 11)^2$. Cả hai đều tốt, nên $G = C_4$ theo @prop:cgal-c4-d4.
:::

::: solution exr:cgal-cyclic-cubic-7
Cho $\zeta = e^{2\pi i/7}$, nên $c_k = \zeta^k + \zeta^{-k}$. Khi đó $c_1 + c_2 + c_3 = \zeta + \dots + \zeta^6 = -1$. Ngoài ra $c_1c_2 = c_1 + c_3$, $c_1c_3 = c_2 + c_3$ và $c_2c_3 = c_1 + c_2$, nên $c_1c_2 + c_1c_3 + c_2c_3 = 2(c_1 + c_2 + c_3) = -2$. Và $c_1c_2c_3 = (c_1 + c_3)c_3 = c_2 + c_3 + (c_1 + 2) = 1$, dùng $c_3^2 = c_6 + 2 = c_1 + 2$. Vậy các $c_k$ là các nghiệm của $x^3 + x^2 - 2x - 1$.

Tiếp theo, $c_1^2 - 2 = \zeta^2 + \zeta^{-2} = c_2$, và tương tự $c_2^2 - 2 = \zeta^4 + \zeta^{-4} = c_3$. Vậy $\mathbb{Q}(c_1)$ chứa cả ba nghiệm và là trường phân rã. Đa thức bậc ba không có nghiệm hữu tỉ, vì $f(1) = -1$ và $f(-1) = 1$, nên nó bất khả quy và trường này có bậc 3. Vậy nhóm có cấp 3 và là $A_3$. Điều này phù hợp với @thm:cgal-cubic, vì $\Delta = 49 = 7^2$ là một bình phương.
:::

::: solution exr:cgal-c3-c3
Biệt thức của $f_1f_2$ là $\Delta(f_1)\Delta(f_2)\operatorname{Res}(f_1, f_2)^2 = 49 \cdot 81$, vì $\delta$ của nó là tích của các hiệu nghiệm của $f_1$, các hiệu nghiệm của $f_2$, và các hiệu chéo $\alpha_i - \beta_j$. Vậy 13 không chia hết nó, và $f_1f_2$ có các nghiệm phân biệt. Mẫu của $f_1f_2$ modulo 13 là $1\,1\,1\,3$. Theo @thm:cgal-dedekind, nhóm của $f_1f_2$ chứa một phần tử $\sigma$ giữ cố định ba nghiệm của $f_1$ và di chuyển các nghiệm của $f_2$ theo một 3-chu trình.

Nếu $L_1 = L_2$ thì $\sigma$ giữ cố định $L_1$, nên nó giữ cố định $L_2$ và các nghiệm của $f_2$. Điều đó sai, nên $L_1 \neq L_2$. Khi đó $L_1 \cap L_2$ là một trường con thực sự của $L_1$, và $[L_1 : \mathbb{Q}] = 3$ là số nguyên tố, nên $L_1 \cap L_2 = \mathbb{Q}$. Trường phân rã của $f_1f_2$ là $L_1L_2$. Nhóm của nó ánh xạ vào $\operatorname{Gal}(L_1/\mathbb{Q}) \times \operatorname{Gal}(L_2/\mathbb{Q}) \cong C_3 \times C_3$ bằng phép thu hẹp, và ánh xạ này đơn ánh. Cấp $[L_1L_2 : \mathbb{Q}]$ chia hết 9, vì ánh xạ thu hẹp đơn ánh, và lớn hơn 3, vì $L_1L_2 \neq L_2$. Vậy nó bằng 9. Vậy nhóm là $C_3 \times C_3$.
:::

::: solution exr:cgal-a4-patterns
Biệt thức là $576^2 = 2^{12} \cdot 3^4$, nên mọi số nguyên tố $p \geq 5$ đều được phép trong @thm:cgal-dedekind. Nhóm là $A_4$, gồm phần tử đơn vị, tám 3-chu trình và ba tích hai chuyển vị. Không phần tử nào là 4-chu trình, nên mẫu không bao giờ là $4$ và $f$ khả quy modulo $p$. Các mẫu là $1\,1\,1\,1$, $1\,3$ và $2\,2$, với mật độ $1/12$, $2/3$ và $1/4$ theo @cor:cgal-frobenius-density.
:::

::: solution exr:cgal-guess-from-shares
Phép thử đếm các mẫu $1\,1\,1\,1$, $1\,1\,2$, $2\,2$, $1\,3$ và $4$ trên 2000 số nguyên tố đầu tiên, bỏ qua các số nguyên tố chia hết $\Delta$.

| $f$ | số lần đếm | số nguyên tố đã dùng | nhóm gần nhất |
| --- | --- | --- | --- |
| $x^4 - x - 1$ | 69, 517, 247, 673, 493 | 1999 | $S_4$ |
| $x^4 + 8x + 12$ | 167, 0, 497, 1334, 0 | 1998 | $A_4$ |
| $x^4 + 1$ | 486, 0, 1513, 0, 0 | 1999 | $V_4$ |
| $x^4 - 4x^2 + 2$ | 500, 0, 494, 0, 1005 | 1999 | $C_4$ |
| $x^4 - 2$ | 236, 508, 755, 0, 500 | 1999 | $D_4$ |

Quy về tổng 24, tỉ lệ của các kiểu chu trình như sau. $S_4$ cho 1, 6, 3, 8, 6 và $A_4$ cho 2, 0, 6, 16, 0. $D_4$ cho 3, 6, 9, 0, 6, $C_4$ cho 6, 0, 6, 0, 12, và $V_4$ cho 6, 0, 18, 0, 0. Với $x^4 - 2$, các tỉ lệ đếm được là 0.118, 0.254, 0.378, 0 và 0.250. Chúng nằm gần các tỉ lệ của $D_4$ là 0.125, 0.25, 0.375, 0 và 0.25. Trong mỗi hàng, nhóm gần nhất là nhóm mà `Group` trả về. Riêng các số 0 đã loại bỏ được phần lớn các nhóm. Với $x^4 + 8x + 12$, các số 0 tại $1\,1\,2$ và $4$ chỉ còn lại $A_4$ và $V_4$, và số lượng lớn các 3-chu trình loại bỏ $V_4$.
:::

::: solution exr:cgal-lean-cubic-disc
Định nghĩa `Cubic.discr` là công thức của @prop:cgal-cubic-formula theo bốn trường. Khai triển nó chỉ còn lại phép tính số học, mà `norm_num` làm được.

```lean
example : (⟨1, 0, -3, 1⟩ : Cubic ℚ).discr = 81 := by
  norm_num [Cubic.discr]
```

Mathlib cũng chứng minh rằng `Cubic.discr` bằng tích các bình phương hiệu nghiệm, trong `Cubic.discr_eq_prod_three_roots`. Đó là mối liên hệ với @def:cgal-discriminant.
:::

::: solution exr:cgal-biquadratic
Ở đây $a = c = 0$, nên công thức cho $R = x^3 - bx^2 - 4dx + 4bd = (x - b)(x^2 - 4d)$. Theo @prop:cgal-cubic-formula với $f'(\alpha) = 4\alpha^3 + 2b\alpha$, tích các $f'(\alpha_i)$ bằng $16d$ nhân với $\prod(2\alpha_i^2 + b)$. Các số $2\alpha^2 + b$ là $\pm\sqrt{b^2 - 4d}$, mỗi số hai lần, nên tích đó là $(b^2 - 4d)^2$, và $\Delta = 16d(b^2 - 4d)^2$.

Nếu $d$ là một bình phương thì $R$ có ba nghiệm trong $\mathbb{Q}$, nên $G = V_4$. Nếu không, $R$ có đúng một nghiệm $t = b$, và $t^2 - 4d = b^2 - 4d$, $a^2 - 4(b - t) = 0$. Bây giờ $b^2 - 4d$ không phải là một bình phương, vì nếu không thì $f$ sẽ phân tích thành tích của hai đa thức bậc hai theo $x^2$, và nó khác 0, vì $f$ có các nghiệm phân biệt. Vậy nó tốt đúng khi $(b^2 - 4d)\Delta = 16d(b^2 - 4d)^3$ là một bình phương, tức là khi $d(b^2 - 4d)$ là một bình phương. Khi đó $G = C_4$, và nếu không thì $G = D_4$, theo @prop:cgal-c4-d4.
:::

::: solution exr:cgal-trinomial
Với một nghiệm $\alpha$, $\alpha f'(\alpha) = n\alpha^n + a\alpha = n(-a\alpha - b) + a\alpha = -(n - 1)a\alpha - nb$. Trước hết giả sử $ab \neq 0$, và đặt $c = (n - 1)a$. Khi đó
$$ \prod_i \alpha_if'(\alpha_i) = \prod_i(-c\alpha_i - nb) = c^n\prod_i\Big(-\frac{nb}{c} - \alpha_i\Big) = c^nf\Big(-\frac{nb}{c}\Big) . $$
Nhân ra, $c^nf(-nb/c) = (-1)^nn^nb^n - nbac^{n-1} + bc^n = (-1)^nn^nb^n - b(n - 1)^{n-1}a^n$. Ngoài ra $\prod\alpha_i = (-1)^nb$. Chia ra,
$$ \prod_i f'(\alpha_i) = n^nb^{n-1} + (-1)^{n-1}(n - 1)^{n-1}a^n , $$
và @prop:cgal-cubic-formula cho công thức. Hai vế là các đa thức theo $a$ và $b$ bằng nhau mỗi khi $ab \neq 0$, nên chúng bằng nhau ở mọi nơi.

Với $n = 2$ công thức cho $-(4b - a^2) = a^2 - 4b$. Với $n = 3$ nó cho $-(27b^2 + 4a^3)$, tức công thức $-4p^3 - 27q^2$ với $p = a$, $q = b$.
:::

::: solution exr:cgal-sn-every-n
1. Hệ số cao nhất là $-15 + 10 + 6 = 1$. Modulo 2, $-15 \equiv 1$ và $10 \equiv 6 \equiv 0$, nên $f \equiv f_2$. Tương tự $f \equiv f_3 \pmod 3$ và $f \equiv f_5 \pmod 5$. Đa thức bất khả quy với mỗi bậc tồn tại trên mỗi $\mathbb{F}_p$ theo @thm:ffld-factor-xq, nên $f_2, f_3, f_5$ tồn tại. Với $f_5$, viết $n - 2$ thành một số lẻ hoặc thành $1 + (n - 3)$, và chọn các nhân tử phân biệt.
2. Mỗi đa thức $f_2, f_3, f_5$ có các nhân tử bất khả quy phân biệt modulo số nguyên tố của nó, nên nó có các nghiệm phân biệt ở đó, và $p \nmid \Delta(f)$ với $p = 2, 3, 5$. Modulo 2 mẫu là $n$, nên $f$ bất khả quy và $G$ chứa một $n$-chu trình. Vậy $G$ bắc cầu. Modulo 3 mẫu là $1\,(n - 1)$, cho một $(n - 1)$-chu trình. Modulo 5 mẫu là $2$ cộng các phần lẻ, cho một $\sigma$ có một 2-chu trình và các chu trình lẻ. Nếu $m$ là bội chung nhỏ nhất của các phần lẻ thì $\sigma^m$ là một chuyển vị.
3. $(n - 1)$-chu trình giữ cố định một điểm $i$ và di chuyển các điểm còn lại theo một chu trình. Vậy nhóm con ổn định của $i$ bắc cầu trên các điểm còn lại, và cùng với tính bắc cầu của $G$, điều này làm $G$ bắc cầu trên các cặp có thứ tự gồm hai điểm phân biệt. Liên hợp chuyển vị $(jk)$ bởi một phần tử biến $j, k$ thành $j', k'$ bất kỳ cho $(j'k')$. Vậy $G$ chứa mọi chuyển vị, và $G = S_n$ theo @prop:alt-transpositions-generate.
:::

::: solution exr:cgal-q8
1. Cho $N$ là chuẩn từ $K$ xuống $\mathbb{Q}(\sqrt 3)$, tích của một phần tử với ảnh của nó qua $s$. Khi đó $N(u) = (2 + \sqrt 2)(2 - \sqrt 2)(3 + \sqrt 3)^2 = 2(3 + \sqrt 3)^2$. Nếu $u = w^2$ với $w \in K$ thì $N(u) = N(w)^2$ là một bình phương trong $\mathbb{Q}(\sqrt 3)$. Khi đó $2$ sẽ là một bình phương trong $\mathbb{Q}(\sqrt 3)$, điều này sai. Vậy $x^2 - u$ bất khả quy trên $K$, và $[L : \mathbb{Q}] = 8$.
2. Cho $t$ đổi dấu của $\sqrt 3$. Khi đó $u\,s(u) = 2(3 + \sqrt 3)^2$, $u\,t(u) = 6(2 + \sqrt 2)^2$ và $u\,st(u) = 12$. Vậy
$$ s(u) = \Big(\frac{\sqrt 2(3 + \sqrt 3)}{a}\Big)^2, \quad t(u) = \Big(\frac{\sqrt 6(2 + \sqrt 2)}{a}\Big)^2, \quad st(u) = \Big(\frac{2\sqrt 3}{a}\Big)^2 . $$
Đa thức tối tiểu của $a$ trên $\mathbb{Q}$ có các nghiệm $\pm\sqrt{u}$ và $\pm$ các căn bậc hai của các liên hợp của $u$. Tất cả chúng đều nằm trong $L$, và $L = \mathbb{Q}(a)$ vì $K \subseteq \mathbb{Q}(a)$ theo bậc. Vậy $L$ là một trường phân rã, và $L/\mathbb{Q}$ là Galois.
3. Một phần tử $\rho$ có thu hẹp lên $K$ là $s$ sẽ biến $a$ thành một căn bậc hai của $s(u)$, nên $\rho(a) = \varepsilon\sqrt 2(3 + \sqrt 3)/a$ với $\varepsilon = \pm 1$. Khi đó
$$ \rho^2(a) = \frac{\varepsilon\rho(\sqrt 2)(3 + \sqrt 3)}{\rho(a)} = \frac{-\varepsilon\sqrt 2(3 + \sqrt 3)\,a}{\varepsilon\sqrt 2(3 + \sqrt 3)} = -a . $$
Phép tính tương tự đúng với $t$ và $st$, vì $t$ và $st$ đổi dấu của $\sqrt 6$ và $\sqrt 3$ trong các công thức. Vậy sáu phần tử di chuyển $K$ đều có bình phương là $z\colon a \mapsto -a$, phần tử giữ cố định $K$. Nhóm có cấp 8, và phần tử cấp 2 duy nhất của nó là $z$. Nó không cyclic, vì nó có sáu phần tử cấp 4 và không có phần tử cấp 8. Các nhóm cấp 8 có đúng một phần tử cấp 2 là $C_8$ và $Q_8$, nên nhóm là $Q_8$.
:::

::: solution exr:cgal-stickelberger
Vì $p \nmid \Delta(f)$, phép rút gọn $\bar f$ có các nghiệm phân biệt trong một trường phân rã $\bar L$ trên $\mathbb{F}_p$. Nhóm $\operatorname{Gal}(\bar L/\mathbb{F}_p)$ được sinh bởi $x \mapsto x^p$ (@thm:ffld-galois-cyclic). Ánh xạ này hoán vị các nghiệm của mỗi nhân tử bất khả quy bậc $k$ theo một $k$-chu trình, nên dấu của nó là $(-1)^{n-r}$. Chứng minh của @thm:cgal-discriminant-square chỉ ra rằng $\bar\delta$ được một phần tử giữ cố định đúng khi phần tử đó chẵn, vì $\bar\delta \neq -\bar\delta$. Vậy $\Delta(f) \bmod p = \bar\delta^2$ là một bình phương trong $\mathbb{F}_p$ đúng khi $\bar\delta \in \mathbb{F}_p$, tức đúng khi $n - r$ chẵn.

Với $x^3 - 2$ ta có $\Delta = -108$. Modulo 5, $-108 \equiv 2$, không phải là một bình phương, và $x^3 - 2 = (x + 2)(x^2 - 2x - 1)$ có $r = 2$, nên $n - r = 1$ lẻ. Modulo 7, $-108 \equiv 4 = 2^2$, và $x^3 - 2$ bất khả quy, nên $r = 1$ và $n - r = 2$ chẵn.
:::

::: solution exr:cgal-frobenius-divisions
1. Nếu $\tau = g\sigma g^{-1}$ thì $\langle\tau\rangle = g\langle\sigma\rangle g^{-1}$, nên các phần tử liên hợp nằm trong cùng một phân lớp. Vậy một phân lớp là một hợp của các lớp. Nếu $\langle\sigma\rangle = g\langle\tau\rangle g^{-1}$ thì $\sigma = g\tau^kg^{-1}$ với $k$ nguyên tố cùng nhau với cấp của $\tau$. Mỗi chu trình của $\tau$ có độ dài $\ell$ chia hết cấp đó, nên $\tau^k$ di chuyển cùng các điểm đó theo các chu trình độ dài $\ell$. Vậy $\tau^k$ và $\sigma$ có kiểu chu trình của $\tau$.
2. Trong $S_n$, hai hoán vị có cùng kiểu chu trình thì liên hợp (@thm:alt-conjugacy). Theo phần 1, $\sigma$ có kiểu chu trình của $\tau$, nên $\sigma$ và $\tau$ liên hợp.
3. Nhóm $C_5 = \langle\sigma\rangle$ abel, nên nó có năm lớp, mỗi phần tử một lớp. Các phân lớp của nó là $\{1\}$ và $\{\sigma, \sigma^2, \sigma^3, \sigma^4\}$, vì cả bốn phần tử sinh ra cùng một nhóm con. Định lý của Frobenius cho các mật độ $1/5$ và $4/5$, và do đó cho tỉ lệ của các mẫu $1^5$ và $5$. Định lý Chebotarev cho mật độ $1/5$ với từng $\sigma^k$ riêng rẽ, nên nó phân biệt được bốn lớp của phân lớp thứ hai.
:::

::: solution exr:cgal-hilbert-x5-x-t
1. Modulo 2, $x^5 - x - 1 = (x^2 + x + 1)(x^3 + x^2 + 1)$, với cả hai nhân tử bất khả quy, vì không nhân tử nào có nghiệm trong $\mathbb{F}_2$. Modulo 3 nó bất khả quy. Cả 2 và 3 đều không chia hết $2869$. Vậy $f_1$ bất khả quy trên $\mathbb{Q}$, và theo @thm:cgal-dedekind, $G$ chứa một 5-chu trình và một phần tử $\sigma$ kiểu $2\,3$. Khi đó $\sigma^3$ là một chuyển vị. Một 5-chu trình và một chuyển vị sinh ra $S_5$, như trong @ex:cgal-quintic-s5. Vậy $G = S_5$.
2. $f_0 = x(x^4 - 1)$, và $f_{30}(2) = 32 - 2 - 30 = 0$, nên $f_{30} = (x - 2)(x^4 + 2x^3 + 4x^2 + 8x + 15)$. Cả hai đều khả quy, nên các nhóm của chúng không bắc cầu và không phải là $S_5$.
:::
