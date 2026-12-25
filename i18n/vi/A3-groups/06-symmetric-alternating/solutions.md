---
title: Lời giải
source: content/A3-groups/06-symmetric-alternating/solutions.md
source_hash: "300aaa41"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:alt-cycles
1. $1 \mapsto 4 \mapsto 1$, $2 \mapsto 8 \mapsto 2$ và $3 \mapsto 6 \mapsto 5 \mapsto 3$, còn 7 cố định. Vậy hoán vị là $(1\ 4)(2\ 8)(3\ 6\ 5)$, có cấp $\operatorname{lcm}(2, 2, 3) = 6$.
2. $(1\ 3\ 5\ 7)^2 = (1\ 5)(3\ 7)$, và $(1\ 2\ 3\ 4\ 5\ 6\ 7\ 8)^6 = (1\ 7\ 5\ 3)(2\ 8\ 6\ 4)$, hoán vị này đưa mỗi điểm tiến sáu bước, hay lùi hai bước.
3. Bốn quỹ đạo: $\{1, 2\}$, $\{3, 4, 5\}$, $\{6\}$ và $\{7\}$.
:::

::: answer chk:alt-conjugacy
1. Có, cả hai đều có kiểu chu trình $3 + 2$. Viết $(3\ 4\ 5)(1\ 2)$ phía trên $(1\ 4\ 2)(3\ 5)$ ta được $\sigma = (1\ 3)(2\ 5)$.
2. Kiểu $4 + 1 + 1$ cho $720/(4 \cdot 2!) = 90$ chu trình độ dài 4.
3. Lớp của $(1\ 2)(3\ 4)$ có 3 phần tử, nên tâm hóa tử có $24/3 = 8$ phần tử: $e$, $(1\ 2)$, $(3\ 4)$, $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$, $(1\ 3\ 2\ 4)$ và $(1\ 4\ 2\ 3)$.
:::

::: answer chk:alt-sign
1. $(1\ 2\ 3\ 4)$ có dấu $(-1)^3 = -1$. $(1\ 2)(3\ 4\ 5)$ có dấu $(-1)(+1) = -1$. $(1\ 2\ 3)(4\ 5\ 6\ 7\ 8)$ có dấu $(+1)(+1) = 1$.
2. $(1\ 4) = (1\ 2)(2\ 3)(3\ 4)(2\ 3)(1\ 2)$, theo quy tắc của @prop:alt-transpositions-generate áp dụng hai lần.
3. Nó là $(1\ 2)(3\ 4)(5\ 6)(7\ 8)$, tích của bốn chuyển vị, nên nó là hoán vị chẵn.
:::

::: answer chk:alt-puzzles
1. Ô trống di chuyển 3 hàng và 3 cột, nên $d = 6$ và hoán vị là chẵn.
2. Một phép xoay nửa vòng là $U^2$, và một bình phương luôn chẵn, vì $\operatorname{sgn}(g^2) = (\operatorname{sgn} g)^2 = 1$. Thật vậy, bình phương của mỗi chu trình độ dài 4 là tích của hai chuyển vị, nên $U^2$ là tích của mười chuyển vị.
3. Chu trình độ dài 3 của các khối góc có $\operatorname{sgn}_c = \operatorname{sgn}_e = 1$, và tổng các độ xoắn cũng như tổng các độ lật đều bằng 0. Vậy ba bất biến cho phép vị trí này, và theo phép đếm của @sec:alt-schreier-sims, vị trí đó có thể đạt được.
:::

::: answer chk:alt-alternating
1. $(1\ 2)(3\ 4) = (1\ 2\ 3)(2\ 3\ 4)$ và $(1\ 5)(2\ 3) = (1\ 5\ 2)(5\ 2\ 3)$. Vậy tích bằng $(1\ 2\ 3)(2\ 3\ 4)(1\ 5\ 2)(5\ 2\ 3)$, và tích này bằng $(1\ 5\ 2\ 4\ 3)$.
2. Không. Nó có hai chu trình cùng độ dài lẻ 3, nên tích $(1\ 4)(2\ 5)(3\ 6)$, một hoán vị lẻ, giao hoán với nó.
3. Có. Nó có một chu trình độ dài lẻ, nên tâm hóa tử của nó là $\langle (1\ 2\ 3\ 4\ 5\ 6\ 7) \rangle \subseteq A_7$. Lớp có $7!/7 = 720$ phần tử và tách đôi thành hai lớp, mỗi lớp 360 phần tử.
:::

::: answer chk:alt-simplicity
1. Một nhóm con chuẩn tắc là hợp của các lớp và chứa $e$, nên cấp của nó nằm trong danh sách $1, 13, 16, 21, \dots$ của @thm:alt-a5-simple, và 20 không có trong danh sách đó.
2. Với $\rho = (1\ 2\ 3)$, hoán tử là $(1\ 3)(2\ 4)$, và với $\eta = (1\ 3\ 5)$, hoán tử tiếp theo là $(1\ 5\ 3)$.
3. Không, vì hệ quả đòi hỏi $n \geq 5$. Nhóm $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ chuẩn tắc trong $S_4$.
:::

::: answer chk:alt-schreier-sims
1. Cấp là $5 \cdot 4 \cdot 3 = 60$. Một nhóm con cấp 60 của $S_5$ có chỉ số 2, nên nó chuẩn tắc, và theo @cor:alt-normal-sn nó là $A_5$.
2. Một phép quay giữ cố định đỉnh 1 đưa các đỉnh kề với đỉnh 1 thành các đỉnh kề với đỉnh 1. Vậy quỹ đạo của 2 nằm trong $\{2, 4, 5\}$.
3. Cả ba đều là $e$: $u_2^{-1} s\, u_1 = (1\ 3\ 2)(1\ 2\ 3) = e$, $u_3^{-1} s\, u_2 = (1\ 2\ 3)^3 = e$ và $u_1^{-1} s\, u_3 = (1\ 2\ 3)(1\ 3\ 2) = e$. Nhóm con ổn định của 1 là tầm thường.
:::

## Bài tập

::: solution exr:alt-decompose
1. $1 \mapsto 3 \mapsto 1$, $2 \mapsto 5 \mapsto 2$ và $4 \mapsto 6 \mapsto 4$. Vậy nó là $(1\ 3)(2\ 5)(4\ 6)$, có cấp 2 và dấu $(-1)^3 = -1$.
2. Theo dõi mỗi điểm từ phải sang trái ta được $(1\ 2)(4\ 5)$, với 3 cố định. Cấp của nó là 2 và dấu của nó là 1, đúng như tích của ba chu trình độ dài 3 phải có.
3. Theo @eq:alt-cycle-transpositions đọc theo chiều ngược lại, nó là $(1\ 5\ 4\ 3\ 2)$, có cấp 5 và dấu 1.
:::

::: solution exr:alt-classes-s4
1. Các kiểu $1+1+1+1$, $2+1+1$, $2+2$, $3+1$ và $4$ cho $1$, $24/(2 \cdot 2!) = 6$, $24/(2^2 \cdot 2!) = 3$, $24/3 = 8$ và $24/4 = 6$, và $1 + 6 + 3 + 8 + 6 = 24$.
2. Tâm hóa tử có $24/6 = 4$ phần tử. Bốn lũy thừa của $(1\ 2\ 3\ 4)$ giao hoán với nó, nên tâm hóa tử là $\{ e, (1\ 2\ 3\ 4), (1\ 3)(2\ 4), (1\ 4\ 3\ 2) \}$.
:::

::: solution exr:alt-sign-cycle-type
1. Gọi $c$ là số chu trình. Các kiểu của $S_6$ và dấu $(-1)^{6 - c}$ của chúng là: $1^6$ chẵn, $2+1^4$ lẻ, $2+2+1+1$ chẵn, $2+2+2$ lẻ, $3+1^3$ chẵn, $3+2+1$ lẻ, $3+3$ chẵn, $4+1+1$ lẻ, $4+2$ chẵn, $5+1$ chẵn, $6$ lẻ. Ở đây $1^k$ chỉ $k$ điểm bất động.
2. Nếu $\sigma$ có cấp lẻ, thì mọi độ dài chu trình đều chia hết cấp đó, nên mọi chu trình đều có độ dài lẻ và là hoán vị chẵn.
3. Không: $(1\ 2)(3\ 4)$ là hoán vị chẵn và có cấp 2.
:::

::: solution exr:alt-fifteen-check
1. Hoán vị của các ô là $(1\ 15)(2\ 14)(3\ 13)(4\ 12)(5\ 11)(6\ 10)(7\ 9)$, tích của 7 chuyển vị. Nó là hoán vị lẻ và ô trống ở vị trí gốc, nên không thể đạt tới bàn này.
2. Hoán vị của 16 ô đưa ô $k$ tới ô $k + 1$ với $k \leq 15$, và đưa ô trống từ ô 16 tới ô 1. Nó là một chu trình độ dài 16, có dấu $-1$. Nhưng ô trống đã di chuyển 3 hàng và 3 cột, nên $(-1)^d = 1$. Không thể đạt tới bàn này.
3. Hoán vị là $(2\ 5)(3\ 9)(4\ 13)(7\ 10)(8\ 14)(12\ 15)$, tích của sáu chuyển vị, và nó giữ cố định vị trí gốc của ô trống. Nó là hoán vị chẵn, nên @prop:alt-fifteen-puzzle cho phép nó, và theo @sec:alt-schreier-sims hoặc @exr:alt-fifteen-story, có thể đạt tới bàn này.
:::

::: solution exr:alt-s6-counts
1. Theo @eq:alt-class-size, các cỡ là: $1^6$: 1; $2+1^4$: 15; $2+2+1+1$: 45; $2+2+2$: 15; $3+1^3$: 40; $3+2+1$: 120; $3+3$: 40; $4+1+1$: 90; $4+2$: 90; $5+1$: 144; $6$: 120. Tổng bằng 720.
2. Các kiểu chẵn là $1^6$, $2+2+1+1$, $3+1^3$, $3+3$, $4+2$ và $5+1$ (@exr:alt-sign-cycle-type). Theo @prop:alt-class-split, chỉ có kiểu $5 + 1$ có các độ dài chu trình lẻ và phân biệt, nên chỉ lớp của kiểu này tách đôi. Các lớp của $A_6$ có cỡ $1, 45, 40, 40, 90, 72, 72$, và tổng bằng 360.
:::

::: solution exr:alt-max-order-s10
1. Cấp là bội chung nhỏ nhất của các phần của một phân hoạch của 10. Duyệt qua các phân hoạch, giá trị lớn nhất của bội chung nhỏ nhất là 30, từ $5 + 3 + 2$, chẳng hạn $(1\ 2\ 3\ 4\ 5)(6\ 7\ 8)(9\ 10)$.
2. Kiểu $5 + 3 + 2$ là lẻ, và đó là phân hoạch duy nhất của 10 có bội chung nhỏ nhất bằng 30. Giá trị tiếp theo là 21, từ $7 + 3$, một kiểu chẵn. Vậy cấp lớn nhất trong $A_{10}$ là 21, chẳng hạn là cấp của $(1\ 2\ 3\ 4\ 5\ 6\ 7)(8\ 9\ 10)$.
:::

::: solution exr:alt-conjugators
1. Đặt $\sigma_0 = (1\ 2\ 5\ 3\ 4)$, hoán vị này thỏa mãn yêu cầu theo @sec:alt-conjugacy. Khi đó $\sigma\tau\sigma^{-1} = \sigma_0\tau\sigma_0^{-1}$ khi và chỉ khi $\sigma_0^{-1}\sigma$ giao hoán với $\tau$, tức là $\sigma \in \sigma_0 C_{S_5}(\tau)$. Lớp của kiểu $3 + 2$ có 20 phần tử, nên tâm hóa tử có $120/20 = 6$ phần tử, và có 6 hoán vị $\sigma$ như vậy.
2. Chúng là $(1\ 2\ 5\ 3\ 4)$, $(1\ 2\ 5)(3\ 4)$, $(1\ 4)(3\ 5)$, $(1\ 4\ 3\ 5)$, $(1\ 5\ 3\ 2\ 4)$ và $(1\ 5)(2\ 4\ 3)$. Ba trong số đó là chẵn: hai chu trình độ dài 5 và $(1\ 4)(3\ 5)$.
:::

::: solution exr:alt-two-generators
1. Theo @eq:alt-relabel, $c^k(1\ 2)c^{-k} = (c^k(1)\ \ c^k(2)) = (k{+}1\ \ k{+}2)$. Vậy nhóm sinh bởi $(1\ 2)$ và $c$ chứa mọi chuyển vị kề, và nó là $S_n$ theo @prop:alt-transpositions-generate.
2. Đánh số các đỉnh của một hình vuông từ 1 đến 4 theo vòng. Khi đó $(1\ 2\ 3\ 4)$ là phép quay một phần tư vòng và $(1\ 3)$ là phép phản xạ qua đường chéo đi qua 2 và 4. Cả hai đều là phép đối xứng của hình vuông, nên chúng sinh ra một nhóm con của $D_4$, có cấp nhiều nhất là 8. Nhóm con đó là toàn bộ $D_4$, vì $(1\ 2\ 3\ 4)$ có cấp 4 và $(1\ 3)$ không phải là một lũy thừa của nó.
:::

::: solution exr:alt-cycle-powers
1. Gán nhãn các điểm của $c$ bằng $\mathbb{Z}/k$, sao cho $c$ là phép cộng 1. Khi đó $c^m$ là phép cộng $m$. Các quỹ đạo của $\langle c^m \rangle$ là các lớp kề của nhóm con của $\mathbb{Z}/k$ sinh bởi $m$, nhóm con này được sinh bởi $d$ và có $k/d$ phần tử. Vậy có $d$ quỹ đạo có cỡ $k/d$, và theo @thm:alt-cycle-decomposition, $c^m$ là một chu trình trên mỗi quỹ đạo đó.
2. Khi và chỉ khi $\gcd(k, m) = 1$.
3. Nếu $k$ lẻ, thì $c^{k+1} = c$ và $k + 1$ chẵn, nên $c = (c^{(k+1)/2})^2$. Một chuyển vị không phải là một bình phương, vì các bình phương đều là hoán vị chẵn.
:::

::: solution exr:alt-compute
1. `TestRubik` cho $43\,252\,003\,274\,489\,856\,000$ và `TestRubikTwoFaces` cho $73\,483\,200$.
2. Bài kiểm thử `TestEight` đưa ô trống từ ô 15 (đếm từ 0) đi vòng quanh bốn khối của góc 3 x 3 dưới bên phải và tìm được cấp $20\,160 = 8!/2$.
3. Với mỗi kiểu chu trình của $S_7$ trong một trường hợp, dựng một $\sigma$ có kiểu đó bằng `perm.MustParse`, và so sánh `perm.Mul(perm.Mul(rho, sigma), perm.Mul(rho.Inv(), sigma.Inv()))` với chu trình độ dài 3 hoặc độ dài 5 trong chứng minh. Cả bốn trường hợp đều cho các kết quả đã nêu.
:::

::: solution exr:alt-inverse-conjugate
1. $\sigma^{-1}$ có cùng các chu trình như $\sigma$, chạy theo chiều ngược lại, nên nó có cùng kiểu chu trình, và @thm:alt-conjugacy áp dụng được.
2. Viết $(1\ 2\ 3\ 4\ 5)$ phía trên $(5\ 4\ 3\ 2\ 1)$ ta được $\sigma = (1\ 5)(2\ 4)$, một hoán vị chẵn.
3. Bình phương là $(1\ 3\ 5\ 2\ 4)$. Viết $(1\ 2\ 3\ 4\ 5)$ phía trên nó ta được $\sigma_0 = (2\ 3\ 5\ 4)$, một hoán vị lẻ. Như trong @exr:alt-conjugators, mọi $\sigma$ liên hợp chu trình $x$ độ dài 5 thành $x^2$ đều nằm trong $\sigma_0 C_{S_5}(x)$. Tâm hóa tử có $120/24 = 5$ phần tử, nên nó là $\langle x \rangle \subseteq A_5$, và mọi $\sigma$ như vậy đều lẻ. Vậy $x$ và $x^2$ không liên hợp trong $A_5$, đúng như @prop:alt-class-split dự đoán.
:::

::: solution exr:alt-three-cycles-proof
Gọi $K$ là nhóm con sinh bởi các chu trình $(1\ 2\ k)$. Với ba công thức, hãy theo dõi các điểm từ phải sang trái; với công thức thứ ba, dùng @eq:alt-relabel với $(1\ 2\ a)^{-1} = (1\ a\ 2)$, hoán vị này đưa 1 tới $a$ và giữ cố định $b$ và $c$. Bây giờ lấy một chu trình độ dài 3 bất kỳ. Nếu giá của nó chứa 1 và 2, nó là $(1\ 2\ a)$ hoặc $(1\ a\ 2) = (1\ 2\ a)^{-1}$. Nếu giá chứa đúng một trong hai số 1 và 2, nó là $(1\ a\ b)$ hoặc $(2\ a\ b)$, được cho bởi hai công thức đầu. Nếu giá không chứa số nào trong hai số đó, công thức thứ ba áp dụng được. Vậy $K$ chứa mọi chu trình độ dài 3, và $K = A_n$ theo @prop:alt-three-cycles-generate.
:::

::: solution exr:alt-commutator-sn
1. $[(a\ b), (a\ c)] = \bigl((a\ b)(a\ c)\bigr)^2 = (a\ c\ b)^2 = (a\ b\ c)$. Vậy với $n \geq 3$, $S_n'$ chứa mọi chu trình độ dài 3 và do đó chứa $A_n$. Mọi hoán tử đều chẵn, nên $S_n' \subseteq A_n$. Với $n = 2$ cả hai đều là $\{e\}$.
2. $A_n'$ chuẩn tắc trong $A_n$, và nó không phải là $\{e\}$ vì $A_n$ không abel với $n \geq 4$: $(1\ 2\ 3)$ và $(1\ 2\ 4)$ không giao hoán. Vì $A_n$ là nhóm đơn, $A_n' = A_n$.
3. $A_4 / V$ có cấp 3, nên nó abel và $A_4' \subseteq V$. $A_4'$ chuẩn tắc trong $A_4$ và không phải là $\{e\}$, nên nó là một hợp của các lớp của $A_4$ nằm trong $V$ và có nhiều hơn một phần tử. Theo @ex:alt-classes-a4, nó là $V$.
:::

::: solution exr:alt-normal-s4
Một nhóm con chuẩn tắc là hợp của các lớp và chứa $e$, nên cấp của nó bằng 1 cộng với tổng của một số số trong $3, 8, 6, 6$. Các tổng này là $1, 4, 7, 9, 10, 12, 13, 15, 16, 18, 21, 24$, và các ước của 24 trong số đó là $1, 4, 12, 24$. Cấp 4 chỉ xuất hiện dưới dạng $1 + 3$, cho $V$, một nhóm con. Cấp 12 chỉ xuất hiện dưới dạng $1 + 3 + 8$, cho $A_4$. Vậy các nhóm con chuẩn tắc là $\{e\}$, $V$, $A_4$ và $S_4$.
:::

::: solution exr:alt-a4-no-six
1. Một nhóm con cấp 6 có chỉ số 2, nên nó chuẩn tắc, và nó là một hợp của các lớp của $A_4$ chứa $e$. Các tổng $1 + 3 = 4$, $1 + 4 = 5$, $1 + 3 + 4 = 8$, $1 + 4 + 4 = 9$ và $1 + 3 + 4 + 4 = 12$ cho thấy không có hợp nào có 6 phần tử.
2. Hai chu trình độ dài 3 sinh ra hai nhóm con cấp 3 khác nhau. Vậy nhóm sinh bởi chúng có cấp là bội của 3, lớn hơn 3 và chia hết 12. Cấp đó là 6 hoặc 12, và theo phần 1 nó là 12.
:::

::: solution exr:alt-icosahedron-a5
1. Một phép quay đưa cạnh thành cạnh, nên nó đưa trục cạnh thành trục cạnh, và nó bảo toàn góc vuông. Vậy nó đưa một bộ ba trục cạnh vuông góc thành một bộ ba như vậy. Gọi $\rho$ là phép quay một góc $2\pi/5$ quanh một trục đỉnh. Một phép quay khác phép quay nửa vòng không biến đường thẳng nào thành chính nó ngoại trừ trục của nó, nên $\rho$ di chuyển mọi trục cạnh, và các quỹ đạo của nó trên 15 trục cạnh có cỡ 5. Nếu $\rho$ giữ cố định một bộ ba, nó sẽ hoán vị ba trục của bộ ba đó với các quỹ đạo cỡ 5, điều này không thể xảy ra. Vậy $\rho$ không giữ cố định bộ ba nào. Vì $\rho^5 = e$, nó hoán vị 5 bộ ba theo một chu trình độ dài 5.
2. Tác động là một đồng cấu $\varphi : I \to S_5$. Hạt nhân của nó chuẩn tắc trong $I$ và không phải là $I$, theo phần 1. Vì $I$ là nhóm đơn, hạt nhân là $\{e\}$. Hạt nhân của $\operatorname{sgn} \circ \varphi$ là nhóm con chuẩn tắc có chỉ số nhiều nhất là 2, và $I$ không có nhóm con chuẩn tắc chỉ số 2, nên hạt nhân đó là $I$. Vậy ảnh nằm trong $A_5$.
3. $\varphi$ là đơn ánh, và ảnh của nó có 60 phần tử, nên ảnh đó là toàn bộ $A_5$.
:::

::: solution exr:alt-fifteen-story
1. Nối tiếp một đường đi bởi một đường đi khác cho một đường đi từ vị trí gốc về vị trí gốc, đường đi ngược lại cho nghịch đảo, và đường đi rỗng cho $e$. Vậy $H$ là một nhóm. Theo @prop:alt-fifteen-puzzle, các phần tử của nó đều chẵn.
2. Đặt $T = B \setminus \{f\}$, và gọi $w$ là đường đi từ vị trí gốc đến $f$. Ô trống không bao giờ đi vào một ô của $T$, nên các quân ở đó không di chuyển, và $w$, xem như một hoán vị của các ô, giữ cố định từng ô của $T$. Đưa ô trống đi vòng quanh $B$ từ $f$, theo chiều nào cũng được, sẽ quay vòng ba quân trong $T$, như trong @fig:alt-fifteen-parity. Đi ngược lại theo $w$ cho $w^{-1}$. Kết quả $w^{-1} c\, w$ bằng $c$ theo @eq:alt-relabel, vì $w$ giữ cố định giá của $c$. Hai chiều cho hai chu trình độ dài 3 của $T$.
3. Cho $a \neq b$ là các điểm của $Y$. Có một hoán vị của $Y$ đưa $y_1$ tới $a$ và $y_2$ tới $b$. Nếu hoán vị đó lẻ, hãy nối tiếp nó bởi một chuyển vị của hai điểm khác của $Y$, các điểm này tồn tại vì $|Y| \geq 4$. Kết quả $g$ là hoán vị chẵn, nên nó là tích của các chu trình độ dài 3 của $Y$ (@prop:alt-three-cycles-generate) và nằm trong $K$. Nó giữ cố định $z$, nên $g(y_1\ y_2\ z)g^{-1} = (a\ b\ z)$ thuộc $K$. Các chu trình này, cùng với các chu trình độ dài 3 của $Y$, là tất cả các chu trình độ dài 3 của $Y \cup \{z\}$.
4. Khối $\{11, 12, 15, 16\}$ với $f = 16$ cho các chu trình độ dài 3 của $\{11, 12, 15\}$. Khối $\{10, 11, 14, 15\}$ với $f = 10$, đạt tới bằng đường đi $16, 12, 8, 7, 6, 10$, cho các chu trình độ dài 3 của $\{11, 14, 15\}$. Theo @exr:alt-a4-no-six, các chu trình này sinh ra mọi hoán vị chẵn của $Y = \{11, 12, 14, 15\}$. Bây giờ thêm các ô theo thứ tự $10, 13, 9, 8, 7, 6, 5, 4, 3, 2, 1$ với các bộ ba
$$ \begin{aligned} &\{10, 14, 15\},\ \{10, 13, 14\},\ \{9, 13, 14\},\ \{8, 11, 12\},\ \{7, 10, 11\},\ \{6, 9, 10\}, \\ &\{5, 6, 10\},\ \{4, 7, 8\},\ \{3, 6, 7\},\ \{2, 6, 7\},\ \{1, 5, 6\} . \end{aligned} $$
Mỗi bộ ba là $B \setminus \{f\}$ với một khối $B$ có ô thứ tư $f$ không phải là một góc của bàn, và ô trống có thể đến $f$ bằng cách đi vòng quanh bộ ba. Mỗi bộ ba chứa ô mới và hai ô đã nằm trong $Y$, nên phần 3 áp dụng được ở mỗi bước. Cuối cùng $H$ chứa mọi chu trình độ dài 3 của 15 ô, và $H = A_{15}$.
:::

::: solution exr:alt-gods-number
1. Nước đi đầu tiên có 18 lựa chọn. Mỗi nước đi sau đó xoay một trong 5 mặt còn lại theo một trong 3 cách, nên có 15 lựa chọn.
2. Số vị trí đạt được trong vòng 16 nước đi nhiều nhất là
$$ 1 + \sum_{j=1}^{16} 18 \cdot 15^{j-1} = 1 + \frac{18\,(15^{16} - 1)}{14} \approx 8.4 \cdot 10^{18} , $$
nhỏ hơn $|G| \approx 4.3 \cdot 10^{19}$. Vậy có một vị trí không đạt được trong vòng 16 nước đi.
3. Sắp thứ tự các mặt, và chỉ cho phép xoay mặt đối diện ngay sau khi xoay một mặt nếu mặt đối diện đứng sau trong thứ tự đó. Một chương trình đếm theo mặt cuối cùng tìm được $19\,973\,266\,111\,335\,481\,264 \approx 2.0 \cdot 10^{19}$ dãy có độ dài nhiều nhất là 17, vẫn nhỏ hơn $|G|$. Mỗi vị trí trong vòng 17 nước đi có một dãy ngắn nhất có dạng này, nên có một vị trí cần ít nhất 18 nước đi. Giá trị thực 20 cần đến tính toán của Rokicki và các đồng tác giả.
:::
