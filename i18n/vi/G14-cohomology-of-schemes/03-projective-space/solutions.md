---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/03-projective-space/solutions.md
source_hash: "8dd0f521"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cpsp-opening

1. Đơn thức ứng với $x_0^3$ là $\frac{1}{x_0^4x_1}$, và đơn thức ứng với $x_0x_1^2$ là $\frac{1}{x_0^2x_1^3}$.
2. Với $m = -1$ và $m = -2$.
3. Biểu thức này là một lát cắt ở những nơi $x_0$ và $x_2$ khả nghịch, tức là trên $U_0 \cap U_2$ và trên $U_0 \cap U_1 \cap U_2$. Các $1$-đối xích là các bội của nó trên $U_0 \cap U_2$, và bằng $0$ trên hai tập còn lại. Các $2$-đối xích là các bội của nó trên giao của cả ba tập. Từ $(dc)_{012} = c_{12} - c_{02} + c_{01} = -c_{02}$, ta thấy rằng mỗi $2$-đối xích này là một đối bờ.
:::

::: answer chk:cpsp-cohomology

1. Có $\binom{5}{3} = 10$ đơn thức. Bốn đơn thức có một số mũ $-3$ và ba số mũ $-1$, chẳng hạn $\frac{1}{x_0^3x_1x_2x_3}$. Sáu đơn thức có hai số mũ $-2$ và hai số mũ $-1$, chẳng hạn $\frac{1}{x_0^2x_1^2x_2x_3}$.
2. Ở bậc $1$, ta có $(hc)_0 = c_{20} = -c_{02}$. Ở bậc $2$, ta có $(hc)_{01} = c_{201} = c_{012}$ và $(hc)_{02} = c_{202} = 0$. Với $c = (c_{01}, c_{02})$, đối xích $hc$ là $b$ với $b_0 = -c_{02}$ và $b_1 = b_2 = 0$, nên $(dhc)_{01} = (dhc)_{02} = c_{02}$. Mặt khác, $(dc)_{012} = c_{01} - c_{02}$, nên $(hdc)_{01} = c_{01} - c_{02}$ và $(hdc)_{02} = 0$. Tổng là $(c_{01}, c_{02})$.
3. Theo phần 4 của định lý, môđun này là $\mathbb{Z}^3 \otimes \mathbb{Z}/6 = (\mathbb{Z}/6)^3$.
4. Chỉ với $m = -4$. Với $m \geq -3$, số này không âm, và với $m \leq -5$, số này là $-\binom{-m-1}{3} \leq -4$.
:::

::: answer chk:cpsp-pairing

1. Ta có $x_0^2\alpha = \eta$, vì đơn thức thứ hai trở thành $\frac{x_0}{x_1^2x_2^2}$. Ta cũng có $x_1x_2\alpha = \eta$, vì đơn thức thứ nhất trở thành $\frac{1}{x_0^3}$. Vậy $F\alpha = -2\eta$.
2. Ta có $\sigma = x_0\,dx_1 \wedge dx_2 - x_1\,dx_0 \wedge dx_2 + x_2\,dx_0 \wedge dx_1$. Với $dt_i = x_0^{-1}dx_i - x_0^{-2}x_i\,dx_0$, tích là $x_0^{-2}dx_1 \wedge dx_2 - x_0^{-3}x_2\,dx_1 \wedge dx_0 - x_0^{-3}x_1\,dx_0 \wedge dx_2 = x_0^{-3}\sigma$.
3. Ta có $\eta' = \frac{1}{5}\eta$ và $\sigma' = 5\sigma$, nên $\tau' = \tau$.
4. Đó là hệ số của $t_1^{-1}$, tức là $3$.
:::

::: answer chk:cpsp-intersections

1. Ta có $h^0(\mathcal{O}_X(2)) = 15 - 2 = 13$. Ở đây $D = 2$ và $\chi(\mathcal{O}_X) = \binom{4}{4} - 2\binom{2}{4} + \binom{0}{4} = 1$, nên $h^2(\mathcal{O}_X) = 0$.
2. Trong bước cuối cùng, lược đồ $X'$ mà ta cắt có số chiều $n - r + 1 \geq 2$. Vậy $H^1(X', \mathcal{O}_{X'}(m - d_r)) = 0$, và ánh xạ thu hẹp lên $X$ là toàn ánh. Với $r = n$, lược đồ $X'$ là một đường cong, và nhóm này có thể khác $0$.
3. Câu trả lời là “không”: tích $x_1 \cdot x_0x_2$ là một bội của $x_0x_1$, nhưng $x_1$ thì không. Lược đồ $X$ chứa mặt phẳng $x_0 = 0$ và đường thẳng $x_1 = x_2 = 0$, và số chiều của $X$ là $2$.
4. Ta có $\binom{d-1}{3} = 10$ chỉ với $d = 6$.
:::

::: answer chk:cpsp-bott

1. Với $q = 0$: số $4$ khi $m = 3$ và số $\binom{5}{4}\binom{3}{2} = 15$ khi $m = 4$. Với $q = 2$: số $1$ khi $m = 0$. Với $q = 3$: số $\binom{4}{2}\binom{1}{1} = 6$ khi $m = -2$ và số $\binom{5}{3}\binom{2}{1} = 20$ khi $m = -3$.
2. Đó là lát cắt $x_0\,dx_1 \wedge dx_2 - x_1\,dx_0 \wedge dx_2 + x_2\,dx_0 \wedge dx_1$. Ảnh của nó là $x_0(x_1\,dx_2 - x_2\,dx_1) - x_1(x_0\,dx_2 - x_2\,dx_0) + x_2(x_0\,dx_1 - x_1\,dx_0) = 0$.
3. Ta có $\mathcal{T} \cong \Omega^1(3)$, nên $h^0 = \binom{4}{3}\binom{2}{1} = 8$ và $h^1 = h^2 = 0$.
4. Đồng điều của phức Koszul trên $S$ là $k$ (hoặc $A$) ở bậc toàn phần $0$, và nó bị mỗi $x_i$ triệt tiêu. Sau khi ta nghịch đảo $x_i$, đồng điều này bằng $0$. Vậy các phức trên các tập $U_i$ là khớp.
:::

::: answer chk:cpsp-bundles

1. Các hàng có bậc $1$ và $2$, và cả hai có vectơ hệ số đầu $(0, 1)$. Hàng 2 trừ đi $t$ lần hàng 1 là $(-t^{-1}, 0)$. Bây giờ các bậc là $1$ và $-1$, với các vectơ độc lập tuyến tính. Kiểu phân rã là $(1, -1)$.
2. Các sai phân cấp hai là $0$ với $m = 0$, là $2$ với $m = 1$ và là $0$ với $m = 2$. Với $m = -1$, sai phân cấp hai là $1$, vì $h^0(\mathcal{E}(-3)) = 0$. Vậy $a_i = 1$ xuất hiện một lần và $a_i = -1$ xuất hiện hai lần. Kiểu phân rã là $(1, -1, -1)$.
3. Phép nâng cần $H^1(\mathcal{E}(-a_i - 1)) = 0$, và giả thiết chỉ chứa điều này khi $1 < n$. Ngoài ra, từ $\mathcal{O}_H(a) \cong \mathcal{O}_H(b)$ chỉ suy ra được $a = b$ nếu $H$ không phải là một điểm.
4. Ta cần $a_2 \geq -1$. Vậy các kiểu phân rã là $(0, 0)$ và $(1, -1)$.
:::

::: answer chk:cpsp-projective-bundles

1. Ta có $\pi_\ast\mathcal{O}(2) = \operatorname{Sym}^2\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(1)^2 \oplus \mathcal{O}(2)^3$. Vì $\det\mathcal{E} = \mathcal{O}(2)$, ta có $R^2\pi_\ast\mathcal{O}(-4) = (\mathcal{E} \otimes \mathcal{O}(2))^\vee = \mathcal{O}(-2) \oplus \mathcal{O}(-3)^2$.
2. Phần đó nói rằng $\omega \cong \mathcal{O}(-n - 1)$ trên $\mathbb{P}^n_A$, và cho ta ánh xạ vết $H^n(\mathbb{P}^n_A, \omega) \cong A$ của Mục 3.3.
3. Tích này là phân thớ xạ ảnh của $\mathcal{O}^3$ trên $\mathbb{P}^1$ và cũng là phân thớ xạ ảnh của $\mathcal{O}^2$ trên $\mathbb{P}^2$. Phần 5 với $\mathcal{G} = \mathcal{O}$ cho ta các số $h^i(\mathbb{P}^1, \mathcal{O})$ và $h^i(\mathbb{P}^2, \mathcal{O})$. Cả hai cách đều cho $h^0 = 1$ và $h^i = 0$ với $i > 0$.
:::

## Bài tập

::: solution exr:cpsp-table-space
Các nhóm $H^1$ và $H^2$ bằng $0$.

| $m$ | $-7$ | $-6$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ | $1$ | $4$ | $10$ |
| $h^3$ | $20$ | $10$ | $4$ | $1$ | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |
| $\binom{m+3}{3}$ | $-20$ | $-10$ | $-4$ | $-1$ | $0$ | $0$ | $0$ | $1$ | $4$ | $10$ |

Tổng đan dấu là $h^0 - h^3$, và đó là hàng cuối cùng.
:::

::: solution exr:cpsp-basis-line
Một cơ sở là $\frac{1}{x_0^4x_1}, \frac{1}{x_0^3x_1^2}, \frac{1}{x_0^2x_1^3}, \frac{1}{x_0x_1^4}$. Tích với $x_0x_1$ bằng $0$ đối với phần tử đầu tiên và phần tử cuối cùng, vì một số mũ trở thành $0$. Ảnh của hai phần tử còn lại là $\frac{1}{x_0^2x_1}$ và $\frac{1}{x_0x_1^2}$. Vậy ma trận là
$$ \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} , $$
và hạt nhân được sinh bởi lớp đầu tiên và lớp cuối cùng. Theo @thm:cpsp-pairing, phép nhân này là chuyển vị của $x_0x_1 : S_1 \to S_3$, ánh xạ gửi $x_0$ đến $x_0^2x_1$ và gửi $x_1$ đến $x_0x_1^2$.
:::

::: solution exr:cpsp-cubic
Lấy đối đồng điều của $0 \to \mathcal{O}(m - 3) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$. Vì $H^1(\mathcal{O}(m)) = 0$ trên mặt phẳng, ta được $h^0(\mathcal{O}_C(m)) = h^0(\mathcal{O}(m)) - h^0(\mathcal{O}(m - 3))$ và $h^1(\mathcal{O}_C(m)) = h^2(\mathcal{O}(m - 3)) - h^2(\mathcal{O}(m))$. Đối với đẳng thức thứ hai, hãy chú ý rằng $H^2(\mathcal{O}_C(m)) = 0$.

- Với $m < 0$, ta được $h^0 = 0$ và $h^1 = \binom{2-m}{2} - \binom{-m-1}{2} = -3m$.
- Với $m = 0$, ta được $h^0 = 1$ và $h^1 = \binom{2}{2} = 1$.
- Với $m > 0$, ta được $h^0 = \binom{m+2}{2} - \binom{m-1}{2} = 3m$ và $h^1 = 0$.
:::

::: solution exr:cpsp-type-product
Tích này là $\mathcal{O}(1) \oplus \mathcal{O}(4) \oplus \mathcal{O}(-2) \oplus \mathcal{O}(1)$. Vậy kiểu phân rã là $(4, 1, 1, -2)$. Ta được $h^0 = 5 + 2 + 2 = 9$ và $h^1 = h^1(\mathcal{O}(-2)) = 1$.
:::

::: solution exr:cpsp-characteristic
Đặt $H = V_+(x_n)$, tức là $\mathbb{P}^{n-1}_k$. Dãy cần dùng là $0 \to \mathcal{O}(m - 1) \to \mathcal{O}(m) \to \mathcal{O}_H(m) \to 0$. Tổng đan dấu của các số chiều trong dãy khớp dài bằng $0$. Đó chính là quy tắc, kể cả với $n = 1$, khi đó $H$ là một điểm và $\chi_0(m) = 1$.

Ta dùng quy nạp theo $n$. Với $n = 0$, cả hai vế bằng $1$. Cho $n \geq 1$. Đa thức $\binom{m+n}{n}$ thỏa mãn $\binom{m+n}{n} - \binom{m-1+n}{n} = \binom{m+n-1}{n-1}$ với mọi $m \in \mathbb{Z}$, và số này là $\chi_{n-1}(m)$. Vậy $\chi_n(m)$ và $\binom{m+n}{n}$ có cùng các sai phân, và cả hai bằng $1$ tại $m = 0$. Đi lên và đi xuống từ $m = 0$, ta thấy rằng chúng bằng nhau với mọi $m$.
:::

::: solution exr:cpsp-top-module

1. Ta có $x^c \cdot \frac{1}{x^b} = x^{c-b}$. Đây là một phần tử cơ sở nếu $c_j < b_j$ với mọi $j$, và bằng $0$ trong các trường hợp khác. Vậy môđun con này tự do trên $A$ với cơ sở gồm các $\frac{1}{x^{b'}}$ có $1 \leq b_j' \leq b_j$. Hạng của nó là $\prod_j b_j$.
2. Một phần tử là một tổ hợp hữu hạn của các lớp $\frac{1}{x^b}$. Nếu $|c| > \sum_j (b_j - 1)$ thì $c_j \geq b_j$ với một $j$ nào đó, nên $\frac{1}{x^b}$ bị $x^c$ triệt tiêu. Do đó phần tử đã cho bị một lũy thừa đủ lớn của iđêan triệt tiêu. Theo phần 1, hữu hạn phần tử sinh ra một môđun con mà trong đó các số mũ bị chặn. Nhưng $E$ có các phần tử cơ sở với các số mũ tùy ý, và $A \neq 0$.
3. Phép nhân với $x_j$ gửi các phần tử cơ sở có $b_j = 1$ đến $0$ và gửi các phần tử cơ sở còn lại đến các phần tử cơ sở đôi một khác nhau. Vậy $x_j\alpha = 0$ có nghĩa là trong $\alpha$ chỉ xuất hiện các phần tử cơ sở có $b_j = 1$. Nếu điều này đúng với mọi $j$ thì $\alpha$ là một bội của $\eta = \frac{1}{x_0 \cdots x_n}$. Ngược lại, $\eta$ bị mọi $x_j$ triệt tiêu.
:::

::: solution exr:cpsp-disjoint

1. Giả sử hai đường cong không cắt nhau. Tại một điểm của $V_+(F)$, dạng thuần nhất $G$ là một phần tử khả nghịch, sau khi ta chọn một phần tử cơ sở của bó xoắn Serre. Vậy $Y = V_+(FG)$ là hợp rời của các lược đồ con mở $V_+(F)$ và $V_+(G)$. Cả hai có $h^0(\mathcal{O}) = 1$, nên $h^0(\mathcal{O}_Y) = 2$. Nhưng @prop:cpsp-hypersurface nói rằng $h^0(\mathcal{O}_Y) = 1$.
2. Một giao đầy đủ có số chiều $1$ là liên thông (@cor:cpsp-connected), còn $C \cup C'$ thì không. Một đa thức thuộc $(x_0, x_1)$ khi và chỉ khi mỗi đơn thức của nó chứa $x_0$ hoặc $x_1$. Vậy $(x_0, x_1) \cap (x_2, x_3)$ được sinh, như một không gian vectơ, bởi các đơn thức chứa một trong hai biến $x_0, x_1$ và một trong hai biến $x_2, x_3$. Iđêan này được sinh bởi $x_0x_2$, $x_0x_3$, $x_1x_2$, $x_1x_3$.
:::

::: solution exr:cpsp-trivial-canonical
Đặt $X_i = V_+(F_1, \dots, F_i)$. Theo @lem:cpsp-dimension, số chiều của $X_i$ là $n - i$. Dạng thuần nhất $F_i$ không phải là ước của không modulo $F_1, \dots, F_{i-1}$. Vậy phép nhân với $F_i$ là một đẳng cấu từ $\mathcal{O}_{X_{i-1}}(-d_i)$ lên bó iđêan của $X_i$ trong $X_{i-1}$. Theo @thm:smo-adjunction, $\omega_{X_i} \cong \omega_{X_{i-1}}(d_i)|_{X_i}$. Ta bắt đầu với $\omega_{\mathbb{P}^n} \cong \mathcal{O}(-n - 1)$ và lần lượt cộng thêm các $d_i$.

Vì $n = D + c$, điều kiện là $\sum_i (d_i - 1) = D + 1$ với mọi $d_i - 1 \geq 1$. Vậy các kiểu ứng với các phân hoạch của $D + 1$:

- $D = 1$: $(3)$ và $(2, 2)$;
- $D = 2$: $(4)$, $(2, 3)$ và $(2, 2, 2)$;
- $D = 3$: $(5)$, $(2, 4)$, $(3, 3)$, $(2, 2, 3)$ và $(2, 2, 2, 2)$.

Trong phần 3 của @thm:cpsp-intersection, lấy $m = 0$. Tập $J = \varnothing$ cho $1$. Các tập khác có $d_J \leq n$ cho $\binom{n - d_J}{n} = 0$. Tập đầy đủ cho $(-1)^c\binom{-1}{n} = (-1)^{c+n} = (-1)^D$. Vậy $\chi(\mathcal{O}_X) = 1 + (-1)^D$ và $h^D(\mathcal{O}_X) = 1$.
:::

::: solution exr:cpsp-rational-quartic
Đặt $u = t/s$. Trên $s \neq 0$, hàm $x_1/x_0$ trở thành $u$. Trên $t \neq 0$, hàm $x_2/x_3$ trở thành $u^{-1}$. Hai tập này là các nghịch ảnh của $U_0$ và $U_3$, với các vành $k[u]$ và $k[u^{-1}]$. Các nghịch ảnh của $U_1$ và $U_2$ có vành $k[u, u^{-1}]$. Trên đó $x_0/x_1 = u^{-1}$ và $x_2/x_1 = u^2$, còn $x_3/x_2 = u$ và $x_1/x_2 = u^{-2}$. Vậy trên mỗi $U_i$, ánh xạ giữa các vành là toàn ánh, và ánh xạ đã cho là một phép nhúng đóng.

Ta có $\mathcal{O}_C(1) = \mathcal{O}_{\mathbb{P}^1}(4)$. Vậy $h^0(\mathcal{O}_C(1)) = 5$, trong khi $\dim S_1 = 4$. Ánh xạ thu hẹp $S_1 \to H^0(\mathcal{O}_C(1))$ không phải là toàn ánh. Theo phần 1 của @thm:cpsp-intersection, $C$ không phải là giao đầy đủ.

Có $10$ đơn thức bậc $2$, và chúng biến thành $s^{8-e}t^e$, trong đó $e$ là tổng của hai số lấy từ $0, 1, 3, 4$. Mọi $e$ từ $0$ đến $8$ đều xuất hiện. Vậy ánh xạ vào không gian các dạng thuần nhất bậc $8$, có số chiều $9$, là toàn ánh. Hạt nhân của ánh xạ này có số chiều $1$. Nó được sinh bởi $x_0x_3 - x_1x_2$.
:::

::: solution exr:cpsp-exterior-square
Lũy thừa ngoài bậc hai của một tổng các phân thớ đường $\mathcal{L}_i$ là tổng của các $\mathcal{L}_i \otimes \mathcal{L}_j$ với $i < j$. Vậy kiểu phân rã gồm các số $a_i + a_j$ với $i < j$. Với $r = 3$, các số đó là $a_1 + a_2 \geq a_1 + a_3 \geq a_2 + a_3$, và tổng của chúng là $2(a_1 + a_2 + a_3)$. Vậy chúng xác định $a_1 + a_2 + a_3$, và bằng phép trừ, xác định $a_3$, $a_2$ và $a_1$. Với $r = 4$, cả hai kiểu phân rã đều cho $(2, 2, 2, 0, 0, 0)$. Vậy trong trường hợp này $\Lambda^2\mathcal{E}$ không xác định $\mathcal{E}$.
:::

::: solution exr:cpsp-lattices

1. Cho $\mathcal{E}$ là tự do địa phương hạng $r$. Chọn một đẳng cấu $\Gamma(U_0 \cap U_1, \mathcal{E}) \cong W$. Gọi $L_0$ và $L_1$ là các ảnh của $\Gamma(U_0, \mathcal{E})$ và $\Gamma(U_1, \mathcal{E})$. Các môđun này tự do, và các cơ sở của chúng là các cơ sở của $W$. Khi chọn một đẳng cấu khác, cả hai môđun thay đổi bởi cùng một phần tử của $\operatorname{GL}_r(k[t, t^{-1}])$. Ngược lại, một cặp cho ta các bó $\widetilde{L_0}$ trên $U_0$ và $\widetilde{L_1}$ trên $U_1$. Cả hai có thu hẹp là $\widetilde{W}$, và ta dán chúng lại dọc theo thu hẹp đó. Một đẳng cấu giữa hai bó như vậy là một tự đẳng cấu của $W$ biến $L_0$ thành $L_0'$ và $L_1$ thành $L_1'$.
2. Phức Čech của $U_0, U_1$ là $L_0 \times L_1 \to W$, $(a, b) \mapsto b - a$. Hạt nhân của nó là $L_0 \cap L_1$, và đối hạt nhân của nó là $W/(L_0 + L_1)$.
3. Một phần tử của $L_1$ là $(at^{-1} + b, bt)$ với $a, b \in k[t^{-1}]$. Phần tử này thuộc $k[t]^2$ nếu $b = b_0 + b_1t^{-1}$ và $a = -b_1$ với $b_0, b_1 \in k$. Vậy một cơ sở là $(1, t)$ và $(0, 1)$. Đó là một cơ sở của $k[t]^2$, vì định thức bằng $1$. Ta có $(0, 1) = -(t^{-1}, 0) + t^{-1}(1, t)$, nên phép đổi từ cơ sở của $L_1$ có định thức $\pm 1$. Do đó cặp này tương đương với $(k[t]^2, k[t^{-1}]^2)$, và phân thớ là $\mathcal{O} \oplus \mathcal{O}$.
:::

::: solution exr:cpsp-null-correlation
Các hệ số của $s$ trong $V \otimes \mathcal{O}(1)$ là $-x_1, x_0, -x_3, x_2$. Chúng không có không điểm chung. Bó $\Omega^1(2)$ là một hạng tử trực tiếp của $V \otimes \mathcal{O}(1)$ trên mỗi $U_i$, nên giá trị của $s$ trong thớ thặng dư của $\Omega^1(2)$ khác $0$ tại mọi điểm. Như trong chứng minh của @thm:cpsp-splitting, thương $\Omega^1(2)/\mathcal{O}s$ là tự do địa phương, có hạng $2$.

Định thức của $\Omega^1(2)$ là $\omega \otimes \mathcal{O}(6) \cong \mathcal{O}(2)$. Vậy theo @lem:smo-det, thương này có định thức $\mathcal{O}(2)$, và $\det\mathcal{N} \cong \mathcal{O}(2 - 2) = \mathcal{O}$. Dãy sau phép xoắn là
$$ 0 \to \mathcal{O}(m - 1) \to \Omega^1(m + 1) \to \mathcal{N}(m) \to 0 . $$
Trên $\mathbb{P}^3$, các nhóm $H^1$ và $H^2$ của $\mathcal{O}(m - 1)$ bằng $0$. Vậy $H^1(\mathcal{N}(m)) \cong H^1(\Omega^1(m + 1))$. Theo @thm:cpsp-bott, nhóm này là $k$ với $m = -1$ và bằng $0$ trong các trường hợp khác. Vậy $\mathcal{N}$ không phải là một tổng các phân thớ đường. Hơn nữa, $h^0(\mathcal{N}(m)) = h^0(\Omega^1(m + 1)) - h^0(\mathcal{O}(m - 1))$. Số này là $0 - 0 = 0$ với $m = 0$ và là $6 - 1 = 5$ với $m = 1$.
:::

::: solution exr:cpsp-end-tangent
Ta có $\mathcal{T}^\vee = \Omega^1$. Đối ngẫu của dãy Euler là $0 \to \mathcal{O} \to V^\vee \otimes \mathcal{O}(1) \to \mathcal{T} \to 0$. Tích tensor của dãy này với $\Omega^1$ là
$$ 0 \to \Omega^1 \to V^\vee \otimes \Omega^1(1) \to \mathcal{T} \otimes \mathcal{T}^\vee \to 0 . $$
Theo @thm:cpsp-bott, mọi nhóm của $\Omega^1(1)$ bằng $0$: trường hợp $q = 0$ cần $m > 1$, trường hợp $q = p$ cần $m = 0$, và trường hợp $q = n$ cần $m < 1 - n$. Vậy $H^i(\mathcal{T} \otimes \mathcal{T}^\vee) \cong H^{i+1}(\Omega^1)$. Nhóm này là $k$ với $i = 0$ và bằng $0$ với $i > 0$.

Do đó các tự đồng cấu của $\mathcal{T}$ là các phép nhân với một vô hướng. Nếu $\mathcal{T}$ là một tổng trực tiếp của hai bó khác không thì hai phép chiếu là các tự đồng cấu độc lập tuyến tính. Vậy không có tổng nào như vậy.
:::

::: solution exr:cpsp-random-types
Hàm `Split` của chương trình, chạy với cả $7^5 = 16807$ đa thức, cho ta

| kiểu phân rã | $(0, 0)$ | $(1, -1)$ | $(2, -2)$ | $(3, -3)$ |
| --- | --- | --- | --- | --- |
| số đa thức $f$ | $14406$ | $2352$ | $48$ | $1$ |

Vậy kiểu phân rã $(0, 0)$ xuất hiện với xác suất $\frac{6}{7}$. Trong số $100$ đa thức $f$ ngẫu nhiên, ta kỳ vọng có khoảng $86$ đa thức thuộc kiểu này và khoảng $14$ đa thức thuộc kiểu $(1, -1)$.

Định thức bằng $1$, nên kiểu phân rã là $(a, -a)$ với $a \geq 0$, và $a = h^0(\mathcal{E}_f(-1))$. Một lát cắt của $\mathcal{E}_f(-1)$ có các tọa độ $u_1, u_2 \in k[t^{-1}]$ trên $U_1$ sao cho $t^{-1}$ nhân với ma trận rồi nhân với $(u_1, u_2)$ thuộc $k[t]^2$. Hàng thứ hai nói rằng $t^2u_2 \in k[t]$, nên $u_2 = b_0 + b_1t^{-1} + b_2t^{-2}$. Hàng thứ nhất nói rằng $t^{-4}u_1 + t^{-1}fu_2 \in k[t]$. Có một $u_1$ duy nhất khử được mọi số hạng có số mũ từ $-4$ trở xuống. Các hệ số của $t^{-1}, t^{-2}, t^{-3}$ phải bằng $0$, tức là các hệ số của $t^0, t^{-1}, t^{-2}$ trong $fu_2$ phải bằng $0$. Các hệ số đó là $\sum_j c_{j-i}b_j$ với $i = 0, 1, 2$. Vậy $a = 3 - \rho$.
:::

::: solution exr:cpsp-family

1. Với $c = 0$, ma trận là ma trận chéo, và kiểu phân rã là $(1, -1)$. Với $c \neq 0$, lấy hàng 2 trừ đi $c^{-1}t$ lần hàng 1. Bây giờ các hàng là $(t^{-1}, c)$ và $(-c^{-1}, 0)$. Cả hai có bậc $0$, và các vectơ hệ số đầu độc lập tuyến tính. Vậy kiểu phân rã là $(0, 0)$.
2. Phức Čech trên $A$ giống như phức Čech trên một trường, với $A$ thay cho $k$. Một lát cắt của $\mathcal{E}(-1)$ là một cặp $u_1, u_2 \in A[t^{-1}]$ sao cho $t^{-2}u_1 + st^{-1}u_2 \in A[t]$ và $u_2 \in A[t]$. Vậy $u_2 = b \in A$, và hệ số $sb$ của $t^{-1}$ bằng $0$. Do đó $b = 0$ và $u_1 = 0$, và $H^0 = 0$. Trong $H^1$, ta có thể đổi tọa độ thứ hai thành $0$. Khi đó tọa độ thứ nhất được lấy modulo $A[t]$, $t^{-2}A[t^{-1}]$ và các phần tử $sbt^{-1}$ với $b \in A$. Vậy $H^1 = A/(s)$, với lớp của $(t^{-1}, 0)$ là một phần tử sinh.

   Trên thớ, phân thớ $\mathcal{E}_0(-1) = \mathcal{O} \oplus \mathcal{O}(-2)$ có $h^0 = h^1 = 1$. Vậy $H^1 \otimes_A A/(s) = k$ phù hợp với kết quả trên thớ. Nhưng $H^0 \otimes_A A/(s) = 0$, trong khi trên thớ có một lát cắt khác không. Đồng cấu $A \to A/(s)$ không phẳng, nên không áp dụng được @thm:cech-flat-base-change.
:::

::: solution exr:cpsp-hypersurface-pairing

1. Với $n \geq 2$, ta có $H^{n-1}(\mathbb{P}^n_k, \mathcal{O}(m)) = 0$. Vậy dãy $0 \to \mathcal{O}(m - d) \to \mathcal{O}(m) \to \mathcal{O}_Y(m) \to 0$ cho ta một đẳng cấu $\delta$ từ $H^{n-1}(\mathcal{O}_Y(m))$ lên hạt nhân của $F : H^n(\mathcal{O}(m - d)) \to H^n(\mathcal{O}(m))$. Theo @thm:cpsp-pairing, không gian thứ nhất là đối ngẫu của $S_{d-m-n-1} = S_{e-m}$, và ánh xạ này là chuyển vị của $F : S_{e-m-d} \to S_{e-m}$. Hạt nhân của nó gồm các dạng tuyến tính trên $S_{e-m}$ bằng $0$ trên $F S_{e-m-d}$. Đó là các dạng tuyến tính trên $R_{e-m}$.
2. Theo @thm:cpsp-intersection, $H^0(\mathcal{O}_Y(m)) = R_m$. Theo phần 1 với $e - m$, một lớp $\alpha \in H^{n-1}(\mathcal{O}_Y(e - m))$ ứng với dạng tuyến tính $\lambda$ trên $R_m$ sao cho $G\,\delta(\alpha) = \lambda(G)\eta$. Phép nhân với $G \in S_m$ là một cấu xạ giữa các dãy khớp, nên $\delta(G\alpha) = G\,\delta(\alpha)$. Với $m = 0$, phần 1 cho ta $H^{n-1}(\mathcal{O}_Y(e)) \cong \operatorname{Hom}_k(R_0, k) = k$. Vậy tích này là $(G, \lambda) \mapsto \lambda(G)$ trên $R_m \times \operatorname{Hom}_k(R_m, k)$. Không gian $R_m$ có số chiều hữu hạn, nên tích này là hoàn hảo.
3. Với một đường cong phẳng bậc $d$, ta được $h^1(\mathcal{O}_Y(d - 3 - m)) = h^0(\mathcal{O}_Y(m))$. Với một đường cong bậc ba, đẳng thức này là $h^1(\mathcal{O}_C(-m)) = h^0(\mathcal{O}_C(m))$. Cả hai vế là $3m$ với $m > 0$, là $1$ với $m = 0$ và là $0$ với $m < 0$.
:::

::: solution exr:cpsp-general-line
Bài tập này do ta tự đặt ra.

1. Ba dạng thuần nhất này không có không điểm chung. Vậy như trong chứng minh của @thm:cpsp-splitting, đối hạt nhân là tự do địa phương, có hạng $2$, và định thức của nó là $\mathcal{O}(d)$ theo @lem:smo-det. Điều này cũng đúng đối với thu hẹp lên $L$, nên $a_1 + a_2 = d$. Dãy đối ngẫu trên $L$ là
$$ 0 \to \mathcal{O}_L(-a_1) \oplus \mathcal{O}_L(-a_2) \to \mathcal{O}_L^3 \to \mathcal{O}_L(d) \to 0 , \qquad (A, B, C) \mapsto Ax_0^d + Bx_1^d + Cx_2^d . $$
Hãy xoắn dãy này với $a$. Các hệ thức bậc $a$ là các lát cắt của $\mathcal{O}_L(a - a_1) \oplus \mathcal{O}_L(a - a_2)$. Có hệ thức khác không khi và chỉ khi $a \geq a_2$. Với $a < 0$, không có hệ thức khác không nào, nên $a_2 \geq 0$.

2. Giả sử $u_2 = 0$; các trường hợp khác cũng tương tự. Trên $L$, dạng tuyến tính $u_0x_0 + u_1x_1$ bằng $0$. Vậy một trong hai dạng $x_0, x_1$ bằng một hằng số $c$ nhân với dạng kia, chẳng hạn $x_1 = cx_0$. Khi đó $-c^d x_0^d + x_1^d = 0$ là một hệ thức bậc $0$. Vậy $a_2 = 0$ và $a_1 = d$.
3. Vì $a_1 \geq a_2$, ta có $a_2 \leq d/2$. Cho $(A, B, C) \neq 0$ là một hệ thức bậc $a$, và đặt $f = Ax_0^d$, $g = Bx_1^d$, $h = Cx_2^d$. Cả ba có bậc $a + d$. Các đạo hàm $f_x, f_y$ và $f$ chia hết cho $x_0^{d-1}$, nên $W$ cũng vậy. Tương tự, $x_1^{d-1}$ là ước của $W$. Vì $h = -f - g$, ta có $f_xh_y - f_yh_x = -W$, nên $x_2^{d-1}$ cũng là ước của $W$. Trong các dạng tuyến tính $x_0, x_1, x_2$ trên $L$, không có hai dạng nào tỉ lệ với nhau, vì $u_0u_1u_2 \neq 0$.

   Nếu $W \neq 0$ thì bậc $2(a + d) - 2$ của $W$ ít nhất là $3(d - 1)$. Vậy $a \geq \frac{d-1}{2}$. Nếu $W = 0$, hãy nhân với $x$ và $y$ rồi dùng $xf_x + yf_y = (a + d)f$. Ta được $fg_x = f_xg$ và $fg_y = f_yg$. Trong đặc số $0$, từ đó suy ra $f$ và $g$ phụ thuộc tuyến tính. Vậy $x_0^d$ là ước của $B$ hoặc $x_1^d$ là ước của $A$, hoặc $f$ hay $g$ bằng $0$. Nếu $f = 0$ thì $Bx_1^d = -Cx_2^d$, và $x_1^d$ là ước của $C \neq 0$. Trong mọi trường hợp này, $a \geq d$.

   Vậy $a_2 \geq \frac{d-1}{2}$, và cùng với $a_2 \leq \frac{d}{2}$, ta được $a_2 = \lfloor d/2 \rfloor$. Kiểu phân rã trên một đường thẳng tổng quát là $(\lceil d/2 \rceil, \lfloor d/2 \rfloor)$.
4. Với $u_0x_0 + u_1x_1 + u_2x_2 = 0$, lũy thừa thứ $p$ cho ta $u_0^px_0^p + u_1^px_1^p + u_2^px_2^p = 0$. Đây là một hệ thức bậc $0$ trên mọi đường thẳng. Vậy kiểu phân rã là $(p, 0)$ trên mọi đường thẳng.
:::

::: solution exr:cpsp-lean
```lean
import Mathlib.Data.Sym.Card
import Mathlib.Data.Finsupp.Multiset
import Mathlib.SetTheory.Cardinal.Finite

open Finset

/-- The exponents of the monomials of degree `m` in `x_0, ..., x_n`. -/
theorem card_monomials (n m : ℕ) :
    Nat.card {a : Fin (n + 1) → ℕ // ∑ i, a i = m} = (m + n).choose n := by
  rw [← Nat.card_congr (Sym.equivNatSumOfFintype (Fin (n + 1)) m),
    Nat.card_eq_fintype_card, Sym.card_sym_eq_choose, Fintype.card_fin,
    show n + 1 + m - 1 = m + n by omega, Nat.choose_symm_add]

/-- The exponents of the classes `1 / x^b` in the top group. -/
theorem card_top_classes (n m : ℕ) :
    Nat.card {b : Fin (n + 1) → ℕ // (∀ i, 1 ≤ b i) ∧ ∑ i, b i = m + n + 1} =
      (m + n).choose n := by
  rw [← card_monomials n m]
  refine Nat.card_congr
    { toFun := fun b => ⟨fun i => b.1 i - 1, ?_⟩
      invFun := fun a => ⟨fun i => a.1 i + 1, fun i => Nat.le_add_left 1 _, ?_⟩
      left_inv := fun b => Subtype.ext (funext fun i => Nat.sub_add_cancel (b.2.1 i))
      right_inv := fun a => Subtype.ext (funext fun i => Nat.add_sub_cancel ..) }
  · have h : ∑ i, (b.1 i - 1) + (n + 1) = ∑ i, b.1 i := by
      rw [← sum_congr rfl fun i _ => Nat.sub_add_cancel (b.2.1 i), sum_add_distrib]
      simp
    have hb := b.2.2
    show ∑ i, (b.1 i - 1) = m
    omega
  · rw [sum_add_distrib, a.2]
    simp [add_assoc]
```

Trên giấy: một đơn thức bậc $m$ là một đa tập gồm $m$ phần tử của $\{0, \dots, n\}$. Có $\binom{n+1+m-1}{m} = \binom{m+n}{n}$ đa tập như vậy. Trong Mathlib, các đa tập có $m$ phần tử lập thành kiểu `Sym`, và `Sym.equivNatSumOfFintype` đếm số lần xuất hiện của mỗi chỉ số. Đối với định lý thứ hai, hãy lấy mỗi số mũ trừ đi $1$. Đây là song ánh $b \mapsto b - 1$ của @thm:cpsp-pairing, và tổng chuyển từ $m + n + 1$ thành $m$.
:::
