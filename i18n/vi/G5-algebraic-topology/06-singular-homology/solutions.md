---
title: "Lời giải"
source: content/G5-algebraic-topology/06-singular-homology/solutions.md
source_hash: "5f358d07"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shom-examples
1. $12 - 30 + 20 = 2$, cùng giá trị như với hình lập phương và tứ diện.
2. Các biên bậc $1$ là các bội của $a + b - c$. Xích $a + b$ không phải một bội như vậy, nên nó không phải một biên. Xích $a + b - c$ bằng $\partial \sigma$, nên nó là một biên.
3. Hạng là $E - V + 1 = 14 - 10 + 1 = 5$.
:::

::: answer chk:shom-chain-complex
1. $\partial_2$ là đơn ánh, nên $H_2 = 0$. Mọi phần tử của $C_1$ đều là chu trình, và các biên là $3 \mathbb{Z} \oplus 0$, nên $H_1 \cong \mathbb{Z}/3 \oplus \mathbb{Z}$. Vì $\partial_1 = 0$, $H_0 = \mathbb{Z}$.
2. $f_*[z] = [f(z)] = [0] = 0$ với mỗi chu trình $z$. Ở đây $f = f' = 0$, và $\partial s + s \partial = 0 = f' - f$ với $s = 0$.
3. $b_0 = 4 - 3 = 1$, $b_1 = 6 - 3 - 3 = 0$ và $b_2 = 4 - 3 = 1$, không có xoắn. Do đó $H_0 \cong \mathbb{Z}$, $H_1 = 0$ và $H_2 \cong \mathbb{Z}$. Đây là các số đếm của biên của một tứ diện, như trong @ex:shom-tetrahedron.
:::

::: answer chk:shom-simplicial
1. $\partial [v_0, v_1, v_2, v_3] = [v_1, v_2, v_3] - [v_0, v_2, v_3] + [v_0, v_1, v_3] - [v_0, v_1, v_2]$. Biên của tổng này có mười hai số hạng. Cạnh $[v_i, v_j]$ xuất hiện trong hai tam giác chứa nó, mỗi dấu một lần. Chẳng hạn, $[v_2, v_3]$ xuất hiện với dấu $+$ trong $\partial [v_1, v_2, v_3]$ và với dấu $-$ trong $-\partial [v_0, v_2, v_3]$. Do đó tổng bằng $0$.
2. Lấy hai tam giác $[v_0, v_1, v_2]$ có cùng ba mặt, dán dọc theo biên của chúng. Cấu trúc này cần $3$ đỉnh và $3$ cạnh. Không cấu trúc nào với hai tam giác cần ít hơn: mỗi cạnh nằm trên hai cạnh của các tam giác, nên $2E = 3F = 6$, và khi đó $\chi(S^2) = 2$ cho $V = 3$.
3. Các biên là $m \, \partial \sigma + n \, \partial \tau = (n - m)(a - b) + (m + n) c$. Để được $c$ ta cần $n = m$ và $m + n = 1$, hệ này không có nghiệm nguyên. Để được $2 c$, lấy $m = n = 1$: $\partial (\sigma + \tau) = 2c$.
:::

::: answer chk:shom-singular
1. Mỗi mặt $\sigma \circ \delta_i$ là đơn hình $1$ chiều hằng $c_x$ tại $x$, nên $\partial \sigma = c_x - c_x + c_x = c_x$.
2. Các thành phần liên thông đường là $[1, 2]$, $\{ 0 \}$ và mỗi điểm $1/n$ với $n \ge 2$. Một đường trong không gian này không thể rời một điểm dạng $1/n$, vì các điểm này là cô lập. Một đường xuất phát từ $0$ là hằng: ảnh của nó liên thông và chứa $0$, và mỗi tập liên thông chứa $0$ và một điểm khác sẽ chứa cả một khoảng. Do đó $H_0$ là nhóm abel tự do hạng $\aleph_0$, theo @thm:shom-h0.
3. $H_0(X) \cong \mathbb{Z}^2$, nên $\tilde{H}_0(X) \cong \mathbb{Z}$.
:::

::: answer chk:shom-invariance
1. Điểm $x$ là đơn hình kỳ dị $0$ chiều $\Delta^0 \to X$ có giá trị $x$. Khi đó $P x$ là đường $t \mapsto F(x, t)$ từ $f(x)$ tới $g(x)$, và $\partial P x = g(x) - f(x)$.
2. Với $G = F \circ (\sigma \times \mathrm{id})$, @eq:shom-prism cho $P \sigma = G \circ [v_0, w_0, w_1] - G \circ [v_0, v_1, w_1]$. Hai tam giác cắt hình vuông $\Delta^1 \times I$ dọc theo đường chéo từ $v_0$ tới $w_1$.
3. Nón trên đường tròn co rút được, nên đồng điều của nó là đồng điều của một điểm: $H_0 \cong \mathbb{Z}$ và $H_n = 0$ với $n \ge 1$.
:::

::: answer chk:shom-hurewicz
1. Phần 3 cho $(f \cdot g) \cdot k \sim (f \cdot g) + k$ và $f \cdot g \sim f + g$, nên $(f \cdot g) \cdot k \sim f + g + k$.
2. $h(a b a^{-1} b^{-1}) = [a] + [b] - [a] - [b] = 0$, và $h(a^2 b^{-1}) = 2 [a] - [b]$.
3. Không gian thấu kính $L(7, r)$, với $r$ bất kỳ nguyên tố cùng nhau với $7$.
:::

::: answer chk:shom-comparison
1. Đặc trưng Euler là $V - E = b_0 - b_1$ theo @eq:shom-euler, và $b_0 = k$ theo @thm:shom-h0. Do đó $b_1 = E - V + k$, và $b_n = 0$ với $n \ge 2$.
2. Phức có một đỉnh, nên nó liên thông và $b_0 = 1$. Khi đó $1 - 3 + 2 = 0 = 1 - 1 + b_2$, nên $b_2 = 0$.
3. Bảng cho $(b_0, b_1, b_2) = (1, 0, 1)$ với $S^2$, $(1, 2, 1)$ với $T^2$, $(1, 0, 0)$ với xoắn $\mathbb{Z}/2$ với $\mathbb{R}P^2$, và $(1, 1, 0)$ với xoắn $\mathbb{Z}/2$ với $K$. Không có hai bộ nào trong số này trùng nhau.
:::

## Bài tập

::: solution exr:shom-dd-triangle
1. $\partial [0, 1, 2] = [1, 2] - [0, 2] + [0, 1]$. Khi đó $\partial \partial [0, 1, 2] = (2 - 1) - (2 - 0) + (1 - 0)$. Đỉnh $0$ xuất hiện dưới dạng $+0$ và $-0$, đỉnh $1$ dưới dạng $-1$ và $+1$, và đỉnh $2$ dưới dạng $+2$ và $-2$. Do đó tổng bằng $0$.
2. $D_1$ là ma trận của @ex:shom-triangle, và $D_2$ là cột $(1, -1, 1)$ trong cơ sở $[0, 1]$, $[0, 2]$, $[1, 2]$. Ba hàng của $D_1$ cho $-1 + 1 + 0 = 0$, $1 + 0 - 1 = 0$ và $0 - 1 + 1 = 0$, nên $D_1 D_2 = 0$.
3. $c = (3, 3, 1)$, $r_1 = 2$ và $r_2 = 1$, và mọi nhân tử bất biến đều bằng $1$. Do đó $b_0 = 3 - 2 = 1$, $b_1 = 3 - 2 - 1 = 0$ và $b_2 = 1 - 1 = 0$. Đồng điều là $\mathbb{Z}$, $0$, $0$. Không gian là một tam giác, lồi nên co rút được. Theo @thm:shom-simplicial-singular và @cor:shom-contractible, đồng điều của nó là đồng điều của một điểm.
:::

::: solution exr:shom-three-points
1. $\Delta^n$ liên thông đường, nên ảnh của nó qua một ánh xạ vào $X$ là một điểm. Do đó có đúng ba đơn hình kỳ dị $n$ chiều, là các ánh xạ hằng có giá trị $p$, $q$ và $r$. Mỗi mặt của một đơn hình hằng là hằng với cùng giá trị. Do đó $C(X) = C(\{ p \}) \oplus C(\{ q \}) \oplus C(\{ r \})$ như các phức xích.
2. Theo @thm:shom-point và phần 1, $H_0(X) \cong \mathbb{Z}^3$ và $H_n(X) = 0$ với $n \ge 1$. Khi đó $\tilde{H}_0(X) \cong \mathbb{Z}^2$, và $\tilde{H}_n(X) = 0$ với $n \ge 1$.
3. Một đường trong $\mathbb{Q}$ có ảnh liên thông. Một tập con liên thông của $\mathbb{Q}$ có hai điểm $x < y$ sẽ chứa một số vô tỉ nằm giữa chúng. Do đó mỗi đường là hằng, và các thành phần liên thông đường là các điểm. Theo @thm:shom-h0, $H_0(\mathbb{Q})$ là nhóm abel tự do trên tập đếm được $\mathbb{Q}$.
:::

::: solution exr:shom-triangle-boundary
1. $c = (3, 3)$ và $D_1$ là ma trận của @ex:shom-triangle, với $r_1 = 2$ và các nhân tử bất biến $1$, $1$. Do đó $H_0 \cong \mathbb{Z}$ và $H_1 \cong \mathbb{Z}^{3 - 2} = \mathbb{Z}$, sinh bởi $[0, 1] + [1, 2] - [0, 2]$.
2. Một đỉnh $v$ và một cạnh $e$ với $\partial e = v - v = 0$. Do đó $H_0 = \mathbb{Z} v$ và $H_1 = \mathbb{Z} e$.
3. $\partial e = \partial f = w - u$ với hai cạnh $e$ và $f$. Khi đó $r_1 = 1$, nên $H_0 \cong \mathbb{Z}$, và các chu trình là các bội của $e - f$. Do đó $H_1 = \mathbb{Z} (e - f)$. Trong cả ba trường hợp, kết quả là $H_0 \cong H_1 \cong \mathbb{Z}$, như @thm:shom-simplicial-singular dự đoán.
:::

::: solution exr:shom-euler-count
Khối hai mươi mặt cho $12 - 30 + 20 = 2$. Nó là một phép tam giác phân của $S^2$, với $b_0 = b_2 = 1$ và $b_1 = 0$, nên @eq:shom-euler cho $1 - 0 + 1 = 2$.

Với hình trụ, đặt các đỉnh $0$, $1$, $2$ trên đường tròn đáy và $3$, $4$, $5$ trên đường tròn đỉnh. Lấy các tam giác $\{0, 1, 3\}$, $\{1, 3, 4\}$, $\{1, 2, 4\}$, $\{2, 4, 5\}$, $\{0, 2, 5\}$ và $\{0, 3, 5\}$. Các cạnh là $6$ cạnh của hai đường tròn và $6$ cạnh xiên, nên $E = 12$. Khi đó $V - E + F = 6 - 12 + 6 = 0$. Hình trụ tương đương đồng luân với $S^1$, với $b_0 = b_1 = 1$, và $1 - 1 = 0$.
:::

::: solution exr:shom-lean-triangle
Tích là một ma trận số nguyên cỡ $3 \times 1$, nên mỗi phần tử đều tính được. Chiến thuật `decide` tính ba phần tử và kiểm tra rằng mỗi phần tử bằng $0$.

```lean
import Mathlib.LinearAlgebra.Matrix.Notation

def d1 : Matrix (Fin 3) (Fin 3) ℤ := !![-1, -1, 0; 1, 0, -1; 0, 1, 1]

def d2 : Matrix (Fin 3) (Fin 1) ℤ := !![1; -1; 1]

example : d1 * d2 = 0 := by
  decide
```

Một chứng minh không dùng `decide` xử lý từng phần tử một: `ext i j; fin_cases i <;> fin_cases j <;> rfl`.
:::

::: solution exr:shom-wedge
1. $\partial a = \partial b = v - v = 0$, nên $H_0 = \mathbb{Z} v$ và $H_1 = \mathbb{Z} a \oplus \mathbb{Z} b \cong \mathbb{Z}^2$. Mọi nhóm bậc cao hơn đều bằng $0$.
2. Một đường tròn trong một phức đơn hình cần ít nhất $3$ đỉnh. Lấy biên của hai tam giác $\{0, 1, 2\}$ và $\{0, 3, 4\}$ có chung đỉnh $0$. Khi đó $c = (5, 6)$ và đồ thị liên thông, nên $r_1 = 4$. Do đó $H_0 \cong \mathbb{Z}$ và $H_1 \cong \mathbb{Z}^{6 - 4} = \mathbb{Z}^2$.
3. $\pi_1$ là nhóm tự do trên $a$ và $b$ theo @prop:svk-wedge, và abel hóa của nó là $\mathbb{Z}^2$, như đã tìm được. Hạt nhân của $h$ là nhóm con hoán tử. Nó gồm các từ trong đó tổng các số mũ của $a$ bằng $0$ và tổng các số mũ của $b$ bằng $0$, chẳng hạn $a b a^{-1} b^{-1}$ và $a^2 b a^{-2} b^{-1}$.
:::

::: solution exr:shom-klein-again
1. Đặt tên các góc $P_0 = (0, 0)$, $P_1 = (1, 0)$, $P_2 = (1, 1)$ và $P_3 = (0, 1)$. Từ $a a b b$ đọc ngược chiều kim đồng hồ đặt $a$ từ $P_0$ tới $P_1$ và từ $P_1$ tới $P_2$, và $b$ từ $P_2$ tới $P_3$ và từ $P_3$ tới $P_0$. Cắt dọc theo $P_0 P_2$. Tam giác $P_0 P_2 P_3$ có các mũi tên $P_2 \to P_3 \to P_0$. Nếu đường chéo hướng từ $P_0$ tới $P_2$, ba mũi tên chạy vòng thành một chu trình. Nếu nó hướng từ $P_2$ tới $P_0$, tam giác $P_0 P_1 P_2$ có chu trình $P_0 \to P_1 \to P_2 \to P_0$. Đường chéo kia thất bại theo cùng cách. Với tâm $O$, lấy bốn tam giác $T_0 = [P_0, P_1, O]$, $T_1 = [P_1, P_2, O]$, $T_2 = [P_2, P_3, O]$ và $T_3 = [P_3, P_0, O]$. Các góc là một đỉnh $v$, và các nan là bốn cạnh $e_0, \ldots, e_3$ từ $v$ tới $O$. Thứ tự của mỗi tam giác phù hợp với các mũi tên trên các cạnh của nó, nên đây là một phức Delta.
2. Các mặt cho $\partial T_0 = e_1 - e_0 + a$, $\partial T_1 = e_2 - e_1 + a$, $\partial T_2 = e_3 - e_2 + b$ và $\partial T_3 = e_0 - e_3 + b$. Ngoài ra $\partial e_i = O - v$ và $\partial a = \partial b = 0$. Do đó $r_1 = 1$ và $H_0 \cong \mathbb{Z}$. Nếu $\sum m_i T_i$ là một chu trình, các hệ số của $a$ và $e_1$ cho $m_0 + m_1 = 0$ và $m_0 = m_1$, nên $m_0 = m_1 = 0$, và khi đó $m_2 = m_3 = 0$. Do đó $H_2 = 0$ và $r_2 = 4$, và $b_1 = 6 - 1 - 4 = 1$. Các chu trình có cơ sở $a$, $b$, $e_1 - e_0$, $e_2 - e_1$, $e_3 - e_2$. Ba biên đầu tiên biểu diễn ba vectơ cơ sở cuối dưới dạng $-a$, $-a$ và $-b$. Khi đó biên thứ tư trở thành $2a + 2b = 0$. Do đó $H_1 \cong \langle a, b \mid 2(a + b) \rangle \cong \mathbb{Z} \oplus \mathbb{Z}/2$, như trong @prop:shom-klein.
3. Chu trình $a + b$ có cấp $2$: nó là cạnh đáy nối tiếp bởi cạnh trên, hai vòng tại $v$. Hai lần nó bằng $\partial (T_0 + T_1 + T_2 + T_3)$.
:::

::: solution exr:shom-chain-homotopic
1. $f \simeq f$ bởi $s = 0$. Nếu $s$ cho $f \simeq f'$, thì $-s$ cho $f' \simeq f$. Nếu $s$ cho $f \simeq f'$ và $s'$ cho $f' \simeq f''$, thì $\partial (s + s') + (s + s') \partial = (f' - f) + (f'' - f') = f'' - f$.
2. Vì $g \partial = \partial g$, ta được $\partial (g s) + (g s) \partial = g (\partial s + s \partial) = g f' - g f$.
3. Một đồng luân từ $0$ tới ánh xạ đồng nhất là một ánh xạ $s_0 \colon C_0 \to C_1$, $s_0(1) = k$. Ở bậc $0$ nó sẽ cho $\partial_1 s_0 (1) = 2k = 1$, phương trình này không có nghiệm nguyên. Do đó không có đồng luân như vậy. Vì $\partial_1$ là đơn ánh, $H_1(C) = 0$, và cả hai ánh xạ đều cảm sinh $0$ trên nó. Nhưng $H_0(C) = \mathbb{Z}/2$, ở đó ánh xạ đồng nhất cảm sinh ánh xạ đồng nhất và $0$ cảm sinh $0$. Điều này phù hợp với @prop:shom-chain-homotopy.
:::

::: solution exr:shom-reduced-point
1. Mỗi $C_n$ là $\mathbb{Z}$, với đơn hình hằng làm phần tử sinh, với $n \ge -1$. Ánh xạ $\partial_n$ là $\sum_{i=0}^{n} (-1)^i$, bằng $0$ khi $n$ lẻ và bằng $1$ khi $n \ge 2$ chẵn, và $\partial_0 = \varepsilon$ là ánh xạ đồng nhất. Do đó phức là $\cdots \xrightarrow{1} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{1} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{1} \mathbb{Z} \to 0$. Tại mỗi vị trí, một trong hai ánh xạ là đẳng cấu và ánh xạ kia bằng $0$. Do đó hạt nhân bằng ảnh ở mọi nơi, và phức là khớp.
2. Với $n \ge 1$, hai phức trùng nhau ở các bậc $n - 1$, $n$ và $n + 1$, nên $\tilde{H}_n(X) = H_n(X)$. Ngoài ra $H_0(X) \cong \tilde{H}_0(X) \oplus \mathbb{Z}$, và $\tilde{H}_{-1}(X) = 0$ vì $\varepsilon$ là toàn ánh khi $X \ne \emptyset$. Do đó mọi nhóm rút gọn đều triệt tiêu khi và chỉ khi $H_0(X) \cong \mathbb{Z}$ và $H_n(X) = 0$ với $n \ge 1$. Theo @thm:shom-h0, $H_0(X) \cong \mathbb{Z}$ nghĩa là $X$ có một thành phần liên thông đường.
3. Cho $i$ là phép nhúng của $\{ x_0 \}$ và $r$ là ánh xạ hằng, nên $r \circ i$ là ánh xạ đồng nhất. Khi đó $C(X) = \operatorname{im} i_\sharp \oplus \ker r_\sharp$ như các phức xích, và $C(X) / C(\{ x_0 \}) \cong \ker r_\sharp$. Do đó đồng điều của nó là hạt nhân của $r_* \colon H_n(X) \to H_n(\{ x_0 \})$. Với $n \ge 1$, đích bằng $0$, và hạt nhân là $H_n(X) = \tilde{H}_n(X)$. Với $n = 0$, ánh xạ $r_*$ gửi mỗi lớp $[x]$ tới $1$, nên nó là ánh xạ mà $\varepsilon$ cảm sinh trên $H_0(X)$. Hạt nhân của nó là $\ker \varepsilon / B_0(X) = \tilde{H}_0(X)$.
:::

::: solution exr:shom-mobius
1. Các góc tạo thành hai đỉnh, $v = (0, 0) = (1, 1)$ và $w = (1, 0) = (0, 1)$. Cho $b$ là cạnh trái từ $v$ tới $w$, được dán với cạnh phải từ $(1, 1)$ tới $(1, 0)$. Cho $e$ là cạnh đáy từ $v$ tới $w$, $f$ là cạnh trên từ $w$ tới $v$, và $c$ là đường chéo từ $(0, 0)$ tới $(1, 1)$, một vòng tại $v$. Các tam giác $\sigma = [(0, 0), (1, 1), (1, 0)]$ và $\tau = [(0, 0), (0, 1), (1, 1)]$ có các mặt phù hợp với các mũi tên này, nên đây là một phức Delta.
2. $\partial b = \partial e = w - v$, $\partial f = v - w$ và $\partial c = 0$, nên $H_0 \cong \mathbb{Z}$ và $r_1 = 1$. Các mặt cho $\partial \sigma = b - e + c$ và $\partial \tau = f - c + b$. Các chu trình có cơ sở $b - e$, $b + f$, $c$, và trong cơ sở này $\partial \sigma = (b - e) + c$ và $\partial \tau = (b + f) - c$. Hai vectơ này cùng với $c$ tạo thành một cơ sở, nên $H_1 \cong \mathbb{Z}$, sinh bởi $c$. Hai biên độc lập, nên $H_2 = 0$.
3. Dải co rút biến dạng về đường tròn giữa của nó, theo @ex:htpy-mobius. Do đó @thm:shom-homotopy-invariance và @cor:shom-h1-examples cho $H_1 \cong \mathbb{Z}$, như đã tìm được. Mép của dải là chu trình $e + f$, và $e + f = (b + c) + (c - b) = 2c$ theo modulo các biên. Do đó mép đồng điều với hai lần phần tử sinh.
:::

::: solution exr:shom-dunce-hat
1. Đặt tên các góc của tam giác là $P_0$, $P_1$, $P_2$. Từ đó đặt $a$ từ $P_0$ tới $P_1$, từ $P_1$ tới $P_2$, và từ $P_0$ tới $P_2$, vì chữ cái cuối $a^{-1}$ chạy từ $P_2$ trở về $P_0$. Ba mũi tên phù hợp với thứ tự $P_0 < P_1 < P_2$. Do đó tam giác $T = [P_0, P_1, P_2]$ không cần cắt, và ta được một phức Delta với một đỉnh, một cạnh và một tam giác, với $d_0 T = d_1 T = d_2 T = a$.
2. $\partial a = 0$ và $\partial T = a - a + a = a$. Do đó $H_0 \cong \mathbb{Z}$, $H_1 = \mathbb{Z} a / \mathbb{Z} a = 0$, và $H_2 = 0$ vì $\partial (m T) = m a$.
3. @prop:cw-presentation cho $\pi_1 = \langle a \mid a a a^{-1} \rangle = \langle a \mid a \rangle = 1$, nên $H_1 = 0$ theo @thm:shom-hurewicz. Một không gian co rút được có đồng điều của một điểm, phù hợp với phần 2.
:::

::: solution exr:shom-compute-snf
1. Chương trình in ra $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ cho mặt xuyến, $\mathbb{Z}$, $\mathbb{Z}/2$, $0$ cho mặt phẳng xạ ảnh, và $\mathbb{Z}$, $0$, $0$, $\mathbb{Z}$ cho biên của đơn hình $4$ chiều. Phép kiểm thử `TestTriangulations` trong `homology_test.go` kiểm tra các giá trị này.
2. Với mặt xuyến, $D_1$ có sáu nhân tử bất biến bằng $1$ và $D_2$ có mười ba. Với mặt phẳng xạ ảnh, $D_1$ có năm nhân tử bằng $1$, và $D_2$ có chín nhân tử bằng $1$ và một nhân tử bằng $2$. Với biên của đơn hình $4$ chiều, $c = (5, 10, 10, 5)$, và các hạng là $4$, $6$, $4$, với mọi nhân tử bằng $1$. Đặc trưng Euler của mặt xuyến là $7 - 21 + 14 = 0 = 1 - 2 + 1$. Với mặt phẳng xạ ảnh, nó là $6 - 15 + 10 = 1 = 1 - 0 + 0$. Với biên của đơn hình $4$ chiều, nó là $5 - 10 + 10 - 5 = 0 = 1 - 0 + 0 - 1$.
3. Các số đếm trở thành $c = (7, 21, 13)$, vì mỗi cạnh nằm trong một tam giác thứ hai. Các chu trình $2$ chiều duy nhất của mặt xuyến là các bội của tổng có dấu của cả $14$ tam giác, và không bội khác không nào tránh được tam giác đã bỏ. Do đó $Z_2 = 0$, $b_2 = 0$ và $r_2 = 13$. Hạng $r_1 = 6$ không đổi, nên $b_1 = 21 - 6 - 13 = 2$ vẫn giữ nguyên. Mặt xuyến bỏ đi một tam giác mở tương đương đồng luân với tổng nêm của hai đường tròn, và $\chi = 7 - 21 + 13 = -1 = 1 - 2$.
:::

::: solution exr:shom-prism-proof
1. Cho $G = F \circ (\sigma \times \mathrm{id})$, và viết $[\ldots]$ thay cho $G \circ [\ldots]$. Khi đó $P \sigma = [v_0, w_0, w_1] - [v_0, v_1, w_1]$. Biên của nó là
$$ \big( [w_0, w_1] - [v_0, w_1] + [v_0, w_0] \big) - \big( [v_1, w_1] - [v_0, w_1] + [v_0, v_1] \big) . $$
Đường chéo $[v_0, w_1]$ triệt tiêu. Ở đây $[w_0, w_1] = g \circ \sigma$ và $[v_0, v_1] = f \circ \sigma$. Các cạnh bên là $[v_0, w_0] = P(\sigma(e_0))$ và $[v_1, w_1] = P(\sigma(e_1))$, và $P \partial \sigma = [v_1, w_1] - [v_0, w_0]$. Tổng là $\partial P \sigma + P \partial \sigma = g \circ \sigma - f \circ \sigma$.
2. Bây giờ $P \sigma = Q_0 - Q_1 + Q_2$ với $Q_0 = [v_0, w_0, w_1, w_2]$, $Q_1 = [v_0, v_1, w_1, w_2]$ và $Q_2 = [v_0, v_1, v_2, w_2]$. Mười hai mặt cùng với dấu của chúng trong $\partial P \sigma$ là
$$ \begin{aligned} & [w_0, w_1, w_2] - [v_0, w_1, w_2] + [v_0, w_0, w_2] - [v_0, w_0, w_1] \\ & - [v_1, w_1, w_2] + [v_0, w_1, w_2] - [v_0, v_1, w_2] + [v_0, v_1, w_1] \\ & + [v_1, v_2, w_2] - [v_0, v_2, w_2] + [v_0, v_1, w_2] - [v_0, v_1, v_2] . \end{aligned} $$
Hai mặt bên trong $[v_0, w_1, w_2]$ và $[v_0, v_1, w_2]$ triệt tiêu. Theo phần 1 áp dụng cho ba cạnh của $\sigma$,
$$ P \partial \sigma = [v_1, w_1, w_2] - [v_1, v_2, w_2] - [v_0, w_0, w_2] + [v_0, v_2, w_2] + [v_0, w_0, w_1] - [v_0, v_1, w_1] . $$
Biểu thức này triệt tiêu sáu mặt nằm trên các mặt bên của lăng trụ. Phần còn lại là $[w_0, w_1, w_2] - [v_0, v_1, v_2] = g \circ \sigma - f \circ \sigma$.
3. Cho $z$ là một chu trình $1$ chiều. Phần 1, mở rộng tuyến tính, cho $g_\sharp z - f_\sharp z = \partial P z + P \partial z = \partial P z$. Do đó $g_*[z] = f_*[z]$ trong $H_1$. Phần 2 cho cùng kết quả với $H_2$.
:::

::: solution exr:shom-hurewicz-proof
1. Chứng minh của @thm:shom-hurewicz cho thấy $\Phi$ triệt tiêu trên $B_1(X)$. Do đó hạn chế của $\Phi$ lên $Z_1(X)$ phân tích qua $Z_1(X) / B_1(X) = H_1(X)$.
2. Lấy $\gamma_{x_0}$ là đường hằng. Với một vòng $f$ tại $x_0$, $\bar{\Phi} \bar{h} (q[f]) = \Phi(f) = q[\langle f \rangle] = q[f]$, vì $\langle f \rangle \simeq_p f$.
3. Cho $z = \sum_k m_k \sigma_k$ là một chu trình. Khi đó $\bar{\Phi}[z] = \sum_k m_k \, q[\langle \sigma_k \rangle]$, và phép tính trong chứng minh rằng $h$ là toàn ánh cho $\bar{h} \bar{\Phi} [z] = h \big( \prod_k [\langle \sigma_k \rangle]^{m_k} \big) = [z]$.
4. Cho $\gamma'_x$ là các đường khác, và đặt $\lambda(x) = q[\gamma'_x \cdot \bar{\gamma}_x]$, một lớp vòng tại $x_0$. Với $\sigma$ từ $x$ tới $y$, $\gamma'_x \cdot \sigma \cdot \bar{\gamma}'_y \simeq_p (\gamma'_x \cdot \bar{\gamma}_x) \cdot (\gamma_x \cdot \sigma \cdot \bar{\gamma}_y) \cdot (\gamma_y \cdot \bar{\gamma}'_y)$. Do đó $\Phi'(\sigma) = \Phi(\sigma) + \lambda(x) - \lambda(y)$. Mở rộng $\lambda$ tuyến tính lên $C_0(X)$. Khi đó $\Phi' = \Phi - \lambda \circ \partial$, và hai ánh xạ trùng nhau trên các chu trình.
:::

::: solution exr:shom-torus-ranks
1. Hai đỉnh bất kỳ trong $7$ đỉnh đều căng một cạnh, vì $21 = \binom{7}{2}$. Do đó khung $1$ chiều là đồ thị đầy đủ, nên liên thông. Khi đó $b_0 = 1 = 7 - r_1$, nên $r_1 = 6$.
2. Mỗi cạnh nằm trong đúng hai tam giác. Trong $\partial z$, hệ số của một cạnh là $\pm m \pm m'$, trong đó $m$ và $m'$ là các hệ số của hai tam giác chứa nó. Do đó một chu trình có $m' = \pm m$. Sáu tam giác tại đỉnh $0$ là $\{0, 1, 3\}$, $\{0, 2, 3\}$, $\{0, 2, 6\}$, $\{0, 4, 6\}$, $\{0, 4, 5\}$ và $\{0, 1, 5\}$. Theo thứ tự vòng này, mỗi tam giác có chung một cạnh với tam giác kế tiếp. Ánh xạ $i \mapsto i + 1$ cho điều tương tự tại mỗi đỉnh. Một cạnh nằm trong một tam giác tại mỗi đầu mút của nó, và khung $1$ chiều liên thông theo phần 1. Do đó hai tam giác bất kỳ được nối bởi một dãy tam giác có cạnh chung. Vậy một chu trình được xác định bởi một hệ số, và $Z_2$ có hạng không quá $1$. Hạng bằng $1$, vì $H^\Delta_2 \cong H_2(T^2) \cong \mathbb{Z}$ theo @thm:shom-simplicial-singular và @prop:shom-torus. Do đó $r_2 = 14 - 1 = 13$.
3. $b_1 = 21 - 6 - 13 = 2$. Theo @thm:shom-simplicial-singular và @cor:shom-h1-examples, $H^\Delta_1 \cong H_1(T^2) \cong \mathbb{Z}^2$, không có xoắn. Do đó mọi nhân tử bất biến của $D_2$ đều bằng $1$.
:::

::: solution exr:shom-genus-two
1. Đặt tên các góc $P_0, \ldots, P_7$. Mọi góc là một đỉnh. Cắt dọc theo các đường chéo $u_i$ từ $P_0$ tới $P_i$ với $i = 2, \ldots, 6$, và cho mỗi đường chéo hướng ra xa $P_0$. Các cạnh tại $P_0$ là $a_1$ từ $P_0$ tới $P_1$ và $b_2$ từ $P_0$ tới $P_7$, cũng hướng ra xa $P_0$. Do đó trong mỗi tam giác $P_0 P_i P_{i+1}$, góc $P_0$ đứng đầu. Cạnh đối diện quyết định thứ tự của hai góc còn lại. Điều này cho một phức Delta với $1$ đỉnh, $4 + 5 = 9$ cạnh và $6$ tam giác.
2. Đặt $u_1 = a_1$ và $u_7 = b_2$. Cho $\ell_i$ là chữ cái trên cạnh $P_i P_{i+1}$, và $\eta_i = \pm 1$ là số mũ của nó, với $i = 1, \ldots, 6$. Cho $T_i$ là tam giác trên $P_0 P_i P_{i+1}$, và $y_i = \eta_i T_i$. Khi đó $\partial y_i = \eta_i \ell_i + u_i - u_{i+1}$, nên
$$ \partial y_1 = a_1 + b_1 - u_2 , \quad \partial y_2 = u_2 - a_1 - u_3 , \quad \partial y_3 = u_3 - b_1 - u_4 , $$
$$ \partial y_4 = u_4 + a_2 - u_5 , \quad \partial y_5 = u_5 + b_2 - u_6 , \quad \partial y_6 = u_6 - a_2 - b_2 . $$
Mọi cạnh đều là chu trình. Năm quan hệ đầu biểu diễn $u_2, \ldots, u_6$ theo $a_1$, $b_1$, $a_2$, $b_2$, và khi đó quan hệ thứ sáu tự động đúng. Do đó $H_1 \cong \mathbb{Z}^4$, với cơ sở $a_1, b_1, a_2, b_2$, và $r_2 = 5$. Tổng $y_1 + \cdots + y_6$ có biên bằng $0$, nên $H_2 \cong \mathbb{Z}^{6 - 5} = \mathbb{Z}$. Ngoài ra $H_0 \cong \mathbb{Z}$.
3. $\chi = 1 - 9 + 6 = -2 = 1 - 4 + 1$, bằng $2 - 2g$ với $g = 2$, như trong bảng.
:::

::: solution exr:shom-poincare1900
1. Viết $D_n = U \operatorname{diag}(d_1, \ldots, d_{r_n}, 0, \ldots) V$ với các nhân tử bất biến $d_i$ của $D_n$, và với $U$ và $V$ unimodular. Định thức của chúng bằng $\pm 1$, nên chúng vẫn khả nghịch theo modulo $p$. Do đó hạng của $D_n$ trên $\mathbb{Z}/p$ là số các $d_i$ không chia hết cho $p$. Theo @thm:shom-snf-homology, các nhân tử $d_i > 1$ của $D_n$ là các hệ số xoắn của $H_{n-1}$. Do đó hạng này là $r_n - t_{n-1}(p)$. Khi đó $b_n^{(p)} = c_n - (r_n - t_{n-1}(p)) - (r_{n+1} - t_n(p)) = b_n + t_n(p) + t_{n-1}(p)$.
2. $\mathbb{R}P^2$ có $b = (1, 0, 0)$ và xoắn $\mathbb{Z}/2$ trong $H_1$. Do đó $b^{(2)} = (1, 1, 1)$ và $b^{(3)} = (1, 0, 0)$. Chai Klein có $b = (1, 1, 0)$ và xoắn $\mathbb{Z}/2$ trong $H_1$. Do đó $b^{(2)} = (1, 2, 1)$ và $b^{(3)} = (1, 1, 0)$.
3. $\sum_n (-1)^n (t_n(p) + t_{n-1}(p)) = 0$, vì mỗi $t_n(p)$ xuất hiện hai lần với dấu ngược nhau.
4. Số nguyên tố $2$: $b_1^{(2)}(\mathbb{R}P^2) = 1$, trong khi một điểm có $b_1^{(2)} = 0$.
:::

::: solution exr:shom-noether1925
1. Cho $f(z) = z^2$. Vòng $\omega_1$ đi một vòng được gửi tới $\omega_2$, và @lem:shom-paths, phần 3, cho $\omega_2 \sim \omega_1 + \omega_1$. Do đó $f_*[\omega_1] = 2 [\omega_1]$, và $f_*$ là phép nhân với $2$. Các số Betti ở cả hai phía là $b_1 = 1$. Chúng như nhau đối với ánh xạ đồng nhất và đối với $f$, nên chúng không thấy được $f$.
2. $i_*$ gửi phần tử sinh của $H_1(S^1)$ tới $[a]$, nên $i_*(m) = (m, 0)$ trong cơ sở $[a]$, $[b]$. Ánh xạ $q$ gửi $a$ đi một vòng và gửi $b$ tới một điểm, nên $q_*(m, n) = m$. Ngoài ra $q_* \circ i_*$ là ánh xạ đồng nhất, vì $q \circ i$ là ánh xạ đồng nhất.
3. Nếu $2x = 0$, thì $2 f_*(x) = 0$ trong $\mathbb{Z}$, nên $f_*(x) = 0$. Với phép dán của @prop:shom-klein, ánh xạ $(s, t) \mapsto e^{2 \pi i s}$ xác định tốt, vì $(0, t)$ và $(1, 1 - t)$ đi tới cùng một điểm. Các thớ của nó là các đường tròn $s = \mathrm{const}$. Nó gửi $a$ đi một vòng, nên $f_*[a]$ là một phần tử sinh, và $f_*$ là toàn ánh.
4. Một đẳng cấu là một ánh xạ giữa các nhóm, và định lý cho một đẳng cấu cụ thể, tự nhiên theo $X$. Các số chỉ ghi lại kiểu đẳng cấu của hai nhóm. Chúng không thể cho biết lớp nào tương ứng với lớp nào, các ánh xạ tác động ra sao, hay $\pi_1$ là gì khi nó không abel.
:::
