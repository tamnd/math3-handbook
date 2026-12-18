---
title: Lời giải
source: content/F6-category-theory/03-equivalences/solutions.md
source_hash: "7c7e4c18"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eqv-opening
1. Một cấu xạ từ $2$ đến $3$ là một ma trận cấp $3 \times 2$, có $6$ phần tử trong $K$, nên có $q^6$ cấu xạ. Một ánh xạ tuyến tính $K^2 \to K^3$ được xác định bởi ảnh của hai vectơ cơ sở chuẩn, mỗi ảnh là một trong $q^3$ vectơ, nên cũng có $q^6$ ánh xạ. Đây là song ánh của @prop:fnt-mat-vect.
2. Chẳng hạn $\mathbb{R}^3$, các đa thức bậc nhỏ hơn $3$, và các hàm từ một tập có $3$ phần tử đến $\mathbb{R}$.
3. Các vật $3$ và $-3$.
:::

::: answer chk:eqv-isomorphism
1. Có: hàm tử đồng nhất là nghịch đảo của chính nó. Có: nếu $G$ là một nghịch đảo của $F$ và $G'$ là một nghịch đảo của $F'$, thì $G \circ G'$ là một nghịch đảo của $F' \circ F$.
2. Có. Ánh xạ $x \mapsto 1 - x$ là một song ánh, với $x \le y$ trong $P$ khi và chỉ khi $1 - x \le 1 - y$ trong $Q$, nên nó là một đẳng cấu thứ tự.
3. Nó không phải là một song ánh trên các vật. Không có nhóm abel nào bằng $S_3$, nên $S_3$ không nằm trong ảnh, và điều kiện của @prop:eqv-iso-bijective không thỏa mãn.
:::

::: answer chk:eqv-equivalence
1. Các lớp là $\{0\}$ và $\{n, -n\}$ với $n \ge 1$, nên $P/{\sim}$ là xích $0 < 1 < 2 < \dots$, một bản sao của $(\mathbb{N}, \le)$. Trên lớp của $5$, $G$ bằng $5$ hoặc $-5$.
2. Phép lấy đạo hàm gửi $1$ đến $0$ và gửi $t$ đến $1$. Vậy các cột của $G(T)$ là $(0, 0)$ và $(1, 0)$, và $G(T)$ là ma trận có các hàng $(0, 1)$ và $(0, 0)$.
3. Cho $(F, G, \eta, \varepsilon)$ là một tương đương từ $\mathcal{C}$ đến một grupoit $\mathcal{D}$, và $f \colon X \to X'$ là một cấu xạ của $\mathcal{C}$. Khi đó $F(f)$ là một đẳng cấu, nên $G(F(f))$ cũng là một đẳng cấu, theo @prop:fnt-preserves-iso. Theo tính tự nhiên, $f = \eta_{X'}^{-1} \circ G(F(f)) \circ \eta_X$, một hợp thành của các đẳng cấu.
:::

::: answer chk:eqv-criterion
1. Không: các nhóm đều khác rỗng, nên tập rỗng không đẳng cấu với tập nền của một nhóm nào. Với nhóm cũng không. Nhóm tự do trên tập rỗng là nhóm tầm thường, và một nhóm tự do trên một tập khác rỗng có một toàn cấu lên $\mathbb{Z}$, bằng cách gửi mọi phần tử sinh đến $1$, nên nó vô hạn. Vậy $\mathbb{Z}/2$ không đẳng cấu với một nhóm tự do nào. Không hàm tử nào chạm tới mọi vật sai khác đẳng cấu, nên không hàm tử nào là một tương đương.
2. Không. Phép nhúng là đầy đủ và trung thành, nhưng $\mathbb{Z}$ không đẳng cấu với một nhóm hữu hạn nào, nên không phải mọi nhóm abel đều đẳng cấu với một vật của phạm trù con.
3. Các tập hom của $\mathcal{D}'$ là các tập hom của $\mathcal{D}$, nên $F$ vẫn đầy đủ và trung thành khi xem như một hàm tử đến $\mathcal{D}'$. Mỗi vật của $\mathcal{D}'$ đẳng cấu với một $F(X)$ nào đó, theo định nghĩa của $\mathcal{D}'$, và đẳng cấu đó nằm trong $\mathcal{D}'$ vì phạm trù con là đầy. Bây giờ áp dụng @thm:eqv-criterion.
:::

::: answer chk:eqv-skeleton
1. Các nhóm có cấp không quá $4$, sai khác đẳng cấu, là nhóm tầm thường, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/4$ và $\mathbb{Z}/2 \times \mathbb{Z}/2$. Một khung là phạm trù con đầy gồm $5$ nhóm này.
2. Có. Nó có một vật, nên hai vật bất kỳ của nó đều bằng nhau.
3. Các vật $a$ và $b$ đẳng cấu, vì các cấu xạ $a \to b$ và $b \to a$ hợp thành cho các cấu xạ duy nhất $a \to a$ và $b \to b$, tức là các cấu xạ đồng nhất. Vậy phạm trù con đầy gồm một vật $a$ là một khung. Nó là phạm trù $\mathsf{1}$.
:::

::: answer chk:eqv-duality
1. Đối ngẫu của một ánh xạ tuyến tính đơn ánh là toàn ánh, và đối ngẫu của không gian vectơ không là không gian vectơ không. Theo ngôn ngữ của @prop:eqv-preserves, một tương đương đối ngẫu hoán đổi đơn cấu và toàn cấu.
2. Các đồng cấu $\mathcal{P}(\{1, 2\}) \to \mathcal{P}(\{1, 2, 3\})$ là các nghịch ảnh theo các ánh xạ $\{1, 2, 3\} \to \{1, 2\}$, nên có $2^3 = 8$ đồng cấu. Theo chiều ngược lại có $3^2 = 9$ đồng cấu.
3. Đại số Boole có $2$ phần tử là $\mathcal{P}$ của một tập có một phần tử. Đại số Boole có $1$ phần tử, trong đó $0 = 1$, là $\mathcal{P}(\varnothing)$.
:::

::: answer chk:eqv-invariance
1. Có: ánh xạ rỗng là ánh xạ duy nhất từ $\varnothing$ đến một tập. Trong khung, đó là vật $0$, tập rỗng $\{0, \dots, -1\}$. Trong $\mathsf{FinBool}$, đó là $\mathcal{P}(\varnothing)$, đại số có một phần tử. Một tương đương đối ngẫu đảo ngược các mũi tên, nên đại số này là vật cuối: mọi đại số Boole có đúng một đồng cấu đến nó.
2. Có. Khung của nó có một vật cho mỗi số tự nhiên, và mỗi tập hom là một tập, nên khung là nhỏ. Theo @thm:eqv-skeleton, $\mathsf{FinSet}$ tương đương với khung này.
3. Số vật, hoặc tính chất là phạm trù khung. Phạm trù $\mathsf{1}$ và phạm trù có hai vật và một cấu xạ giữa hai vật bất kỳ là tương đương, và chúng khác nhau ở cả hai điểm đó.
:::

## Bài tập

::: solution exr:eqv-exponent-two
Một không gian vectơ trên $\mathbb{F}_2$ cần có $0 \cdot a = 0$ và $1 \cdot a = a$, nên phép nhân vô hướng được xác định bởi nhóm. Phép nhân này thỏa mãn các tiên đề: tiên đề duy nhất cần kiểm tra là $(1 + 1) a = a + a = 0 = 0 \cdot a$, và nó đúng vì $a + a = 0$. Vậy phép chuyển từ các nhóm này sang các không gian trên $\mathbb{F}_2$ là một song ánh trên các vật, với ánh xạ quên làm nghịch đảo. Một đồng cấu $f$ thỏa mãn $f(0 \cdot a) = 0$ và $f(1 \cdot a) = f(a)$, nên nó tuyến tính, và một ánh xạ tuyến tính là một đồng cấu. Các tập hom bằng nhau, và @prop:eqv-iso-bijective cho đẳng cấu.
:::

::: solution exr:eqv-two-one
Một hàm tử $\mathsf{1} \to \mathsf{2}$ chạm tới một vật, $0$ hoặc $1$. Vật còn lại không đẳng cấu với vật đó, vì $\mathsf{2}$ không có cấu xạ $1 \to 0$. Vậy hàm tử không thỏa mãn điều kiện thứ hai của @thm:eqv-criterion. Một hàm tử $\mathsf{2} \to \mathsf{1}$ gửi tập hom rỗng $\mathsf{2}(1, 0)$ đến tập hom của $\mathsf{1}$, tập này có một phần tử. Vậy nó không đầy. Theo @thm:eqv-criterion, không hàm tử nào là một tương đương. Một chứng minh khác: cả hai phạm trù đều là phạm trù khung, nên theo @exr:eqv-skeletons-iso một tương đương sẽ là một đẳng cấu, trong khi chúng có số vật khác nhau.
:::

::: solution exr:eqv-preorder-skeleton
Mỗi $a$ chia hết $a$, và nếu $a$ chia hết $b$ và $b$ chia hết $c$ thì $a$ chia hết $c$. Vậy quan hệ chia hết là một tiền thứ tự. Hai số nguyên chia hết lẫn nhau khi và chỉ khi $b = \pm a$, nên các lớp là $\{0\}$ và $\{n, -n\}$ với $n \ge 1$. Phạm trù con đầy gồm $0, 1, 2, \dots$ là một khung: các số tự nhiên với thứ tự chia hết. Mọi số nguyên đều chia hết $0$, nên $0$ là phần tử lớn nhất, và $1$ là phần tử nhỏ nhất.
:::

::: solution exr:eqv-initial
Trong $\mathrm{Mat}_K$, vật $0$ có đúng một cấu xạ $0 \to m$, ma trận rỗng cấp $m \times 0$, và đúng một cấu xạ $m \to 0$, ma trận rỗng cấp $0 \times m$. Vậy $0$ vừa là vật đầu vừa là vật cuối, và nó là vật duy nhất như vậy, vì $\mathrm{Mat}_K$ là phạm trù khung. Trong $\mathsf{FinVect}_K$, các không gian vectơ không vừa là vật đầu vừa là vật cuối: một ánh xạ tuyến tính đi từ một không gian vectơ không gửi $0$ đến $0$, và ánh xạ duy nhất đến một không gian vectơ không là ánh xạ không. Một không gian $V \ne 0$ không là vật đầu cũng không là vật cuối, vì nó có ít nhất hai ánh xạ $V \to V$ và ít nhất hai ánh xạ $K \to V$. Hàm tử $M$ gửi $0$ đến $K^0$, một không gian vectơ không.
:::

::: solution exr:eqv-group-categories
Một đẳng cấu $\varphi \colon G \to H$ cho một hàm tử $\mathsf{B}G \to \mathsf{B}H$ là một đẳng cấu phạm trù, nên hai phạm trù tương đương. Ngược lại, cả hai phạm trù đều có một vật, nên chúng là phạm trù khung, và theo @exr:eqv-skeletons-iso một tương đương giữa chúng là một đẳng cấu phạm trù. Một đẳng cấu $\mathsf{B}G \to \mathsf{B}H$ là một song ánh $G \to H$ giữ các tích và phần tử đơn vị, tức là một đẳng cấu nhóm.
:::

::: solution exr:eqv-opposite-equivalence
1. Cho $(F, G, \eta, \varepsilon)$ là một tương đương. Các hàm tử $F^{\mathrm{op}}$ và $G^{\mathrm{op}}$ tác động như $F$ và $G$ trên các vật và các cấu xạ. Các thành phần $\eta_X^{-1} \colon G(F(X)) \to X$ của $\mathcal{C}$ là các cấu xạ $X \to G(F(X))$ của $\mathcal{C}^{\mathrm{op}}$, và các hình vuông tự nhiên của chúng là các hình vuông của $\eta$ đọc theo chiều ngược lại. Vậy $\eta^{-1}$ cho đẳng cấu tự nhiên $1 \Rightarrow G^{\mathrm{op}} \circ F^{\mathrm{op}}$, và tương tự $\varepsilon^{-1}$ cho đẳng cấu tự nhiên còn lại.
2. Ánh xạ $n \mapsto -n$ là một song ánh với $m \le n$ khi và chỉ khi $-n \le -m$, nên nó là một đẳng cấu $(\mathbb{Z}, \le) \to (\mathbb{Z}, \le)^{\mathrm{op}}$.
3. Trong $(\mathbb{N}, \le)$, vật $0$ là vật đầu, vì $0 \le n$ với mọi $n$. Trong tập sắp thứ tự đối, một vật đầu sẽ là một phần tử lớn nhất của $\mathbb{N}$, và không có phần tử như vậy. Theo @prop:eqv-preserves, một tương đương bảo toàn vật đầu, nên hai tập sắp thứ tự bộ phận này không tương đương.
:::

::: solution exr:eqv-polynomials
1. Không gian $P_n$ có cơ sở $1, t, \dots, t^{n-1}$, nên nó có số chiều $n$. Vậy các không gian $P_n$ đôi một không đẳng cấu, và mỗi không gian có số chiều hữu hạn $n$ đẳng cấu với $P_n$. Phạm trù con đầy này là một khung.
2. Gửi $n$ đến $P_n$, và gửi một ma trận cấp $m \times n$ là $A$ đến ánh xạ tuyến tính $P_n \to P_m$ có ma trận trong các cơ sở đã chọn là $A$. Đây là một hàm tử, vì ma trận của một hợp thành là tích của các ma trận. Nó là một song ánh trên các vật, đầy đủ và trung thành, nên theo @prop:eqv-iso-bijective nó là một đẳng cấu phạm trù, và do đó là một tương đương.
3. Phép lấy đạo hàm gửi $1, t, t^2$ đến $0, 1, 2t$. Các cột của ma trận của nó là $(0, 0, 0)$, $(1, 0, 0)$ và $(0, 2, 0)$, nên các hàng của nó là $(0, 1, 0)$, $(0, 0, 2)$ và $(0, 0, 0)$.
:::

::: solution exr:eqv-bijections-skeleton
Phạm trù con đầy của $\mathcal{B}$ gồm các tập $[n] = \{1, \dots, n\}$, với $n \ge 0$, là một khung, vì hai tập hữu hạn đẳng cấu trong $\mathcal{B}$ khi và chỉ khi chúng có cùng số phần tử. Không có song ánh $[m] \to [n]$ nào với $m \ne n$, và các song ánh $[n] \to [n]$ tạo thành $S_n$. Vậy khung này là $\mathcal{S}$, với vật $n$ ứng với $[n]$, và @thm:eqv-skeleton cho $\mathcal{B} \simeq \mathcal{S}$. @ex:eqv-bijections là phần ứng với các tập có $n$ phần tử: ở đó $\mathcal{B}_n \simeq \mathsf{B}S_n$.
:::

::: solution exr:eqv-pointed
1. Ánh xạ đồng nhất của $X$ xác định tại mọi điểm. Với $g$, $h$ và $k$ hợp thành được, $k \circ (h \circ g)$ và $(k \circ h) \circ g$ đều xác định tại $x$ khi và chỉ khi $g(x)$, $h(g(x))$ và $k(h(g(x)))$ đều xác định, và khi đó chúng bằng nhau. Vậy $\mathsf{Par}$ là một phạm trù.
2. Viết $P(f)$ cho thu hẹp đó. Nếu $f(x) \ne y_0$ và $f'(f(x)) \ne z_0$, thì $P(f')(P(f)(x)) = f'(f(x))$. Nếu $f(x) = y_0$, thì $f'(f(x)) = z_0$, nên cả $P(f' \circ f)$ và $P(f') \circ P(f)$ đều không xác định tại $x$. Nếu $f(x) \ne y_0$ và $f'(f(x)) = z_0$, thì cả hai đều không xác định. Ánh xạ đồng nhất đi đến ánh xạ đồng nhất. Vậy $P$ là một hàm tử.
3. Trung thành: $f$ được xác định bởi $P(f)$, vì $f(x) = y_0$ tại những chỗ $P(f)$ không xác định. Đầy: một hàm bộ phận $g \colon X \setminus \{x_0\} \rightharpoonup Y \setminus \{y_0\}$ là $P(f)$ với ánh xạ $f$ bằng $g$ tại những chỗ $g$ xác định và bằng $y_0$ ở những chỗ khác. Mọi vật đều được chạm tới: một tập $Z$ là $P$ của tập có điểm gốc $Z \cup \{Z\}$ với điểm gốc $Z$, vì $Z \notin Z$. Vậy $P$ là một tương đương. Nó không phải là một đẳng cấu phạm trù: các tập có điểm gốc $(\{0, 1\}, 0)$ và $(\{1, 2\}, 2)$ khác nhau nhưng cả hai đều đi đến $\{1\}$.
:::

::: solution exr:eqv-character-compute
1. Một đặc trưng $\chi$ của $A$ được xác định bởi $\chi(1, 0)$, thỏa mãn $2\chi(1, 0) = 0$, và $\chi(0, 1)$, thỏa mãn $4\chi(0, 1) = 0$. Vậy $\chi(1, 0) \in \{0, \tfrac12\}$ và $\chi(0, 1) \in \{0, \tfrac14, \tfrac12, \tfrac34\}$ theo modulo $\mathbb{Z}$, và mỗi cặp như vậy cho một đặc trưng. Có $8$ đặc trưng: $\chi(1, 0) = k/2$ và $\chi(0, 1) = l/4$ theo modulo $\mathbb{Z}$, với $k \in \{0, 1\}$ và $l \in \{0, 1, 2, 3\}$. Ánh xạ $\chi \mapsto (k \bmod 2, l \bmod 4)$ có tính cộng và là song ánh, nên nó là một đẳng cấu $\widehat{A} \to \mathbb{Z}/2 \times \mathbb{Z}/4$.
2. Một đặc trưng $\chi$ của $\mathbb{Z}/4$ với $\chi(1) = \tfrac{k}{4}$ đi đến $\chi \circ i$, với $(\chi \circ i)(1) = \chi(2) = \tfrac{k}{2}$. Vậy $\widehat{i}$ gửi đặc trưng có $\chi(1) = \tfrac14$ đến đặc trưng của $\mathbb{Z}/2$ có giá trị $\tfrac12$ tại $1$, và $\widehat{i}$ là toàn ánh. Ánh xạ $i$ là đơn ánh, vì $2x = 0$ trong $\mathbb{Z}/4$ chỉ khi $x = 0$ trong $\mathbb{Z}/2$.
:::

::: solution exr:eqv-skeletons-iso
1. Đây là đoạn cuối của chứng minh của @thm:eqv-skeleton. Cho $F \colon \mathcal{S} \to \mathcal{S}'$ là một tương đương giữa hai phạm trù khung. Mỗi vật của $\mathcal{S}'$ đẳng cấu với một $F(X)$ nào đó, nên bằng vật đó. Nếu $F(X) = F(X')$, thì $X \cong X'$ theo @lem:eqv-reflect, nên $X = X'$. Vậy $F$ là một song ánh trên các vật, đầy đủ và trung thành, và ta áp dụng được @prop:eqv-iso-bijective.
2. Theo @thm:eqv-skeleton, $\mathcal{S} \simeq \mathcal{C}$ và $\mathcal{T} \simeq \mathcal{D}$. Nếu $\mathcal{C} \simeq \mathcal{D}$, thì $\mathcal{S} \simeq \mathcal{T}$ theo @prop:eqv-inverse và @prop:eqv-compose, và phần 1 biến tương đương này thành một đẳng cấu. Ngược lại, một đẳng cấu $\mathcal{S} \cong \mathcal{T}$ là một tương đương, và phép hợp thành cho $\mathcal{C} \simeq \mathcal{S} \simeq \mathcal{T} \simeq \mathcal{D}$.
:::

::: solution exr:eqv-unique-inverse
Với $Y$ trong $\mathcal{D}$, đặt
$$ \theta_Y = \eta^{-1}_{G'(Y)} \circ G(\varepsilon'_Y)^{-1} \colon G(Y) \to G(F(G'(Y))) \to G'(Y) . $$
Mỗi thừa số là một đẳng cấu, thừa số thứ hai theo @prop:fnt-preserves-iso. Với $g \colon Y \to Y'$, tính tự nhiên của $\varepsilon'$ cho $G(\varepsilon'_{Y'})^{-1} \circ G(g) = G(F(G'(g))) \circ G(\varepsilon'_Y)^{-1}$, và tính tự nhiên của $\eta$ tại $G'(g)$ cho $\eta^{-1}_{G'(Y')} \circ G(F(G'(g))) = G'(g) \circ \eta^{-1}_{G'(Y)}$. Gộp lại, $\theta_{Y'} \circ G(g) = G'(g) \circ \theta_Y$. Vậy $\theta \colon G \Rightarrow G'$ là một đẳng cấu tự nhiên. Các hàm tử $G$ trong chứng minh của @thm:eqv-criterion là các tương đương nghịch đảo của $F$, nên hai hàm tử bất kỳ trong số đó đẳng cấu tự nhiên với nhau.
:::

::: solution exr:eqv-boolean-atoms
1. Viết $b = 2^{x_1} 3^{x_2} 5^{x_3}$ với mỗi $x_i \in \{0, 1\}$, và gửi $b$ đến tập các số nguyên tố $p$ với $p \mid b$. Đây là một song ánh từ $B$ đến $\mathcal{P}(\{2, 3, 5\})$. Nó gửi $\gcd$ đến $\cap$, $\operatorname{lcm}$ đến $\cup$, $30/b$ đến phần bù, $1$ đến $\varnothing$ và $30$ đến $\{2, 3, 5\}$. Vậy $B$ thỏa mãn các tiên đề, vì $\mathcal{P}(\{2, 3, 5\})$ thỏa mãn chúng. Các nguyên tử là $2$, $3$ và $5$, và $X = \{2, 3, 5\}$.
2. Theo @thm:eqv-boolean, một đại số Boole hữu hạn $B$ đẳng cấu với $\mathcal{P}(A)$ với $A$ là tập các nguyên tử của nó, một đại số có $2^{|A|}$ phần tử. Các ước của $12$ gồm $6$ phần tử, và $6$ không phải là một lũy thừa của $2$.
3. Các nguyên tử của các ước của $6$ là $2$ và $3$, và các nguyên tử của các ước của $30$ là $2$, $3$ và $5$. Đồng cấu $h$ gửi nguyên tử $2$ đến $2$, bên dưới nó là nguyên tử $2$, và gửi nguyên tử $3$ đến $15$, bên dưới nó là các nguyên tử $3$ và $5$. Vậy $h = f^{-1}$ với ánh xạ $f \colon \{2, 3, 5\} \to \{2, 3\}$ có $f(2) = 2$ và $f(3) = f(5) = 3$.
:::

::: solution exr:eqv-groupoid-connected
1. Phạm trù con đầy $\mathcal{S}$ gồm các vật đã chọn $X_c$ là một khung của $\mathcal{G}$. Hai vật đã chọn khác nhau thì không đẳng cấu, và trong một grupoit mọi cấu xạ đều là đẳng cấu, nên không có cấu xạ nào giữa chúng. Các cấu xạ $X_c \to X_c$ là các phần tử của $G_c$. Vậy $\mathcal{S}$ là phạm trù trong đề bài, và @thm:eqv-skeleton cho $\mathcal{G} \simeq \mathcal{S}$.
2. Theo @exr:eqv-skeletons-iso, hai grupoit tương đương khi và chỉ khi các khung này đẳng cấu. Một đẳng cấu giữa các khung là một song ánh $c \mapsto c'$ giữa các lớp cùng với một đẳng cấu $G_c \to G'_{c'}$ cho mỗi $c$, như trong @exr:eqv-group-categories.
:::

::: solution exr:eqv-stone
1. $x + x = (x + x)^2 = x + x + x + x$, nên $x + x = 0$. Khi đó $x + y = (x + y)^2 = x + xy + yx + y$, nên $xy + yx = 0$, và $xy = -yx = yx$.
2. Phép toán $\wedge$ có tính kết hợp và giao hoán, và $\vee$ cũng vậy, bằng tính toán trực tiếp. Tính phân phối: $x(y + z + yz) = xy + xz + xyz = xy + xz + (xy)(xz)$, nhờ $x^2 = x$. Tương tự, $\vee$ phân phối đối với $\wedge$. Ngoài ra $x \vee 0 = x$, $x \wedge 1 = x$, $x \wedge x' = x + x^2 = 0$ và $x \vee x' = x + 1 + x + x + x^2 = 1$.
3. Tổng là hiệu đối xứng trong một tập lũy thừa, nên các luật vành đúng trong mọi $\mathcal{P}(X)$, và do đó trong mọi đại số Boole hữu hạn, theo @thm:eqv-boolean. Với một đại số vô hạn, mỗi luật chỉ liên quan đến hữu hạn phần tử, và các phần tử này sinh ra một đại số Boole hữu hạn: các phần tử của nó là các hợp của các phép giao của các phần tử sinh và phần bù của chúng. Luật đúng trong đại số đó. Ngoài ra $x^2 = x \wedge x = x$, và $1$ là phần tử đơn vị của phép nhân.
4. Xuất phát từ một vành, $(x \wedge y') \vee (x' \wedge y)$ bằng $x(1 + y) + (1 + x)y + x(1 + y)(1 + x)y = x + y$, vì $x(1 + x) = 0$. Xuất phát từ một đại số, $x + y + xy$ tính với tổng mới bằng $x \vee y$, như ta kiểm tra được trong một tập lũy thừa. Vậy hai cách chuyển là nghịch đảo của nhau. Một ánh xạ giữ $\wedge$, $\vee$, phần bù, $0$ và $1$ thì giữ các phép toán vành, vì các phép toán này được dựng từ chúng, và chiều ngược lại cũng đúng theo cách tương tự. Vậy hai phạm trù có cùng các vật và cùng các cấu xạ, sai khác song ánh này, và chúng đẳng cấu theo @prop:eqv-iso-bijective. Trong $\mathcal{P}(X)$, tổng là hiệu đối xứng $(S \setminus T) \cup (T \setminus S)$.
:::

::: solution exr:eqv-morita
1. Với một cột $u \in M^n$ và $a \in S$, ta có $(a u)_i = \sum_j a_{ij} u_j$. Các luật môđun suy ra từ các luật của $M$ và các quy tắc nhân ma trận. Một ánh xạ tuyến tính $\varphi \colon M \to M'$ tác động trên từng phần tử của cột, và nó giao hoán với phép nhân này. Vậy $M \mapsto M^n$ là một hàm tử.
2. Các ma trận $r e_{11}$ nhân với nhau theo quy tắc $r e_{11} \cdot s e_{11} = rs\,e_{11}$, nên $r \mapsto r e_{11}$ là một đồng cấu vành $R \to e_{11} S e_{11}$ giữ phần tử đơn vị $e_{11}$ của vành đích. Vành này tác động trên $e_{11} N$. Một ánh xạ tuyến tính $\psi \colon N \to N'$ gửi $e_{11} N$ vào $e_{11} N'$, và điều này cho hàm tử.
3. Một cột $u \in M^n$ có $e_{11} u = (u_1, 0, \dots, 0)$, nên $e_{11}(M^n) \cong M$ qua phần tử đầu tiên. Với $N$, ánh xạ $u \mapsto (e_{11} u, e_{12} u, \dots, e_{1n} u)$ có giá trị trong $(e_{11} N)^n$, vì $e_{11} e_{1j} = e_{1j}$. Nghịch đảo của nó là $(v_1, \dots, v_n) \mapsto \sum_j e_{j1} v_j$: thật vậy, $e_{1k} \sum_j e_{j1} v_j = e_{11} v_k = v_k$ và $\sum_j e_{j1} e_{1j} u = \sum_j e_{jj} u = u$. Nó tuyến tính trên $S$, vì $e_{1i} a = \sum_j a_{ij} e_{1j}$. Cả hai ánh xạ đều tự nhiên, vì chúng được dựng từ tác động của các ma trận cố định, và mọi ánh xạ tuyến tính đều giao hoán với tác động đó. Vậy hai hàm tử là các tương đương nghịch đảo của nhau.
4. Vành $M_2(K)$ không giao hoán: $e_{12} e_{21} = e_{11}$ và $e_{21} e_{12} = e_{22}$. Vậy nó không đẳng cấu với trường $K$.
:::

::: solution exr:eqv-finset-count
1. Có $n^m$ ánh xạ từ một tập có $m$ phần tử đến một tập có $n$ phần tử, với $0^0 = 1$. Tổng theo $0 \le m, n \le 4$ là $1 + 5 + 31 + 121 + 341 = 499$, nhóm theo đích $n = 0, 1, 2, 3, 4$.
2. Các đẳng cấu là các song ánh từ một tập đến chính nó: $0! + 1! + 2! + 3! + 4! = 1 + 1 + 2 + 6 + 24 = 34$.
3. `Classes` tìm thấy $5$ lớp, mỗi lớp ứng với một vật, và `Skeleton` giữ lại mọi vật và mọi cấu xạ. Hai tập khác nhau $\{0, \dots, n - 1\}$ có cỡ khác nhau nên không đẳng cấu, do đó `FinSets(4)` là phạm trù khung và là khung của chính nó.
:::

::: solution exr:eqv-lean-faithful
Hai cấu xạ có cùng ảnh qua `F ⋙ G` thì có cùng ảnh qua `F`, vì `G` trung thành, và khi đó chúng bằng nhau, vì `F` trung thành:

```lean
import Mathlib.CategoryTheory.Equivalence
open CategoryTheory

example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    [F.Faithful] [G.Faithful] : (F ⋙ G).Faithful where
  map_injective := fun h => F.map_injective (G.map_injective h)
```
:::
