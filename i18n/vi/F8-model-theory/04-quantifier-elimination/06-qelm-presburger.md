---
title: "Các số nguyên với phép cộng"
source: content/F8-model-theory/04-quantifier-elimination/06-qelm-presburger.md
source_hash: "c160b4a7"
translator: agent
reviewed_by: ""
---

Trong nhóm $\mathbb{Z}$, ta không thể chia. Bây giờ câu hỏi $\exists x \, (a < 2x \wedge 3x < b)$ có nghiệm hay không phụ thuộc vào nhiều điều hơn là một bất đẳng thức. Mục này tìm ngôn ngữ thích hợp cho các số nguyên, khử các lượng từ, và chứng minh một định lý về số học Presburger mà F2 đã để lại không chứng minh.

## Một bội trong một khoảng

::: example ex:qelm-divisibility (Hai cận)
Nhân các điều kiện $a < 2x$ và $3x < b$ sao cho $x$ có hệ số $6$ trong cả hai: $3a < 6x$ và $6x < 2b$. Trên $\mathbb{Q}$, số $6x$ là tùy ý, nên có một nghiệm khi và chỉ khi $3a < 2b$. Trên $\mathbb{Z}$, số $6x$ là một bội của $6$. Vậy có một nghiệm khi và chỉ khi *một bội của $6$ nằm hẳn giữa $3a$ và $2b$*. Với $a = 0$ và $b = 1$, không có bội nào như vậy giữa $0$ và $2$. Với $a = 0$ và $b = 4$, có một bội, đó là số $6$ nằm giữa $0$ và $8$, và $x = 1$.

Nếu có một bội như vậy, thì có một bội trong sáu số đầu tiên sau $3a$. Vậy trong $\mathbb{Z}$, công thức tương đương với
$$ \bigvee_{r = 1}^{6} \bigl( 3a + r < 2b \; \wedge \; 6 \text{ là ước của } 3a + r \bigr) . $$
Lượng từ không còn nữa, nhưng kết quả dùng tính chia hết cho $6$.
:::

@fig:qelm-divisibility so sánh bốn trường hợp.

::: figure fig:qelm-divisibility {fig=f8-qelm-divisibility width=0.95}
Trục các số $6x$ với bốn cách chọn $a$ và $b$. Đoạn vẽ đậm là khoảng mở từ $3a$ tới $2b$, và các vạch là các bội của $6$. Trong hàng thứ hai và hàng thứ ba, khoảng chứa một bội của $6$. Trong hàng thứ nhất, khoảng chứa các số hữu tỉ nhưng không chứa bội nào của $6$, và trong hàng cuối cùng, khoảng là rỗng.
:::

Ví dụ này gợi ý rằng ta nên thêm vào ngôn ngữ tính chia hết cho các số cố định. Không có tính chia hết thì không thể khử lượng từ (@exr:qelm-even).

## Ngôn ngữ và các tiên đề

Đặt $\mathcal{L}_{\mathbb{Z}} = \{+, <, 0, 1\} \cup \{D_n : n \geq 2\}$, trong đó $D_n$ là một vị từ một ngôi. Trong $\mathbb{Z}$, công thức $D_n(x)$ có nghĩa là $x$ chia hết cho $n$. Với một hạng thức $t$ và $n \in \mathbb{N}$, ta viết $nt$ cho tổng của $n$ hạng thức $t$, và cũng viết $n$ cho $n \cdot 1$. Gọi $T_{\mathbb{Z}}$ là lý thuyết với các tiên đề sau.

1. Cấu trúc là một nhóm abel với một thứ tự tuyến tính, và $x < y$ kéo theo $x + z < y + z$.
2. Ta có $0 < 1$, và không có $x$ nào thỏa mãn $0 < x < 1$.
3. Với mỗi $n \geq 2$: với mỗi $x$, có một $y$ thỏa mãn $x = ny$, hoặc $x = ny + 1$, hoặc ..., hoặc $x = ny + (n - 1)$.
4. Với mỗi $n \geq 2$: $D_n(x)$ đúng khi và chỉ khi $x = ny$ với một $y$ nào đó.

Ngôn ngữ này không có ký hiệu cho dấu trừ. Ta vẫn viết $s - t$ trong các mô hình, vì chúng là các nhóm, và ta có thể viết các công thức mà không dùng dấu trừ: $s - t < u$ có nghĩa là $s < u + t$, và $D_n(s - t)$ có nghĩa là $D_n(s + (n - 1) t)$.

Trong tiên đề 3, số dư là duy nhất. Nếu $ny + r = ny' + r'$ với $0 \leq r < r' < n$, thì $n(y - y') = r' - r > 0$. Vậy $y - y' > 0$, do đó $y - y' \geq 1$ theo tiên đề 2, và $n(y - y') \geq n > r' - r$, mâu thuẫn. Ta viết $x \equiv y \pmod n$ nếu $x - y$ là một bội của $n$ trong mô hình. Mỗi phần tử đồng dư theo môđun $n$ với đúng một trong các số $0, 1, \dots, n - 1$, và do đó cũng đồng dư với đúng một trong các số $1, 2, \dots, n$.

Nhóm $\mathbb{Z}$ là một mô hình của $T_{\mathbb{Z}}$, nhưng không phải là mô hình duy nhất. Theo tính compact, có những mô hình chứa các phần tử lớn hơn mọi $n \cdot 1$. Vậy ta không được dùng việc mỗi phần tử đạt tới được từ $0$ sau hữu hạn bước.

## Bổ đề

Trong bổ đề tiếp theo, mỗi công thức nguyên tử có $x$ chỉ chứa $x$ một lần. Các hạng thức $t$ không chứa $x$ là tổng của các biến $y$ với hệ số nguyên và của một số nguyên.

::: lemma lem:qelm-test-points (Hữu hạn điểm thử)
Cho $\varphi(x, y)$ là một công thức được dựng bằng $\wedge$ và $\vee$ từ các công thức thuộc các dạng
$$ t < x, \qquad x < t, \qquad D_m(x + t), \qquad \neg D_m(x + t), $$
và từ các công thức không chứa $x$. Gọi $B$ là tập các hạng thức $t$ trong các phần $t < x$. Cho $\Delta \geq 1$ là một bội chung của tất cả các $m$ xuất hiện. Gọi $\varphi_{-\infty}$ là công thức $\varphi$ với $\bot$ đặt vào chỗ của mỗi phần $t < x$ và $\neg \bot$ đặt vào chỗ của mỗi phần $x < t$. Khi đó trong mỗi mô hình của $T_{\mathbb{Z}}$, với mọi giá trị của $y$,
$$ \exists x \, \varphi(x, y) \iff \bigvee_{r = 1}^{\Delta} \varphi_{-\infty}(r, y) \; \vee \; \bigvee_{t \in B} \; \bigvee_{r = 1}^{\Delta} \varphi(t + r, y) . $$
:::

::: proof
*Từ trái sang phải.* Cho $x$ là một nghiệm. Công thức $\varphi$ chỉ được dựng bằng $\wedge$ và $\vee$. Vậy công thức này vẫn đúng tại một phần tử khác $x'$ nếu mỗi phần thuộc bốn dạng trên, khi đúng tại $x$, cũng đúng tại $x'$.

*Trường hợp 1: có một $t \in B$ có giá trị nằm dưới $x$.* Cho $t$ là hạng thức có giá trị lớn nhất nằm dưới $x$. Chọn $r \in \{1, \dots, \Delta\}$ thỏa mãn $t + r \equiv x \pmod \Delta$, và đặt $x' = t + r$. Ta khẳng định rằng $x' \leq x$. Ta có $x - t = \Delta w + r$ với một $w$ nào đó. Nếu $w < 0$, thì $w \leq -1$ và $x - t \leq r - \Delta \leq 0$, nhưng $x - t > 0$. Vậy $w \geq 0$ và $x \geq t + r$. Bây giờ ta so sánh các phần. Nếu $s < x$ đúng với một hạng thức $s \in B$, thì $s \leq t < x'$. Nếu $x < s$ đúng, thì $x' \leq x < s$. Các phần chia hết có cùng chân trị tại $x$ và $x'$, vì $\Delta$ chia hết cho mỗi $m$. Vậy $\varphi(t + r, y)$ đúng.

*Trường hợp 2: không $t \in B$ nào có giá trị nằm dưới $x$.* Khi đó mọi phần $t < x$ sai tại $x$. Chọn $r \in \{1, \dots, \Delta\}$ thỏa mãn $r \equiv x \pmod \Delta$. Khi đó mỗi phần đúng tại $x$ thì đúng tại $r$ sau phép thay thế. Vậy $\varphi_{-\infty}(r, y)$ đúng.

*Từ phải sang trái.* Nếu $\varphi(t + r, y)$ đúng, thì $t + r$ là một nghiệm. Giả sử $\varphi_{-\infty}(r, y)$ đúng. Gọi $u$ là phần tử nhỏ nhất trong số $0$ và các giá trị của mọi $t$ trong các phần $t < x$ và $x < t$. Đặt $z = r - u + 1$ và $x = r - \Delta z$. Khi đó $z \geq 1$, nên $x \leq r - z = u - 1$. Do đó mọi phần $t < x$ sai và mọi phần $x < t$ đúng tại $x$. Các phần chia hết có cùng chân trị tại $x$ và $r$. Vậy $\varphi(x, y)$ và $\varphi_{-\infty}(r, y)$ có cùng chân trị, và $x$ là một nghiệm.
:::

Trường hợp 1 là ý tưởng của @ex:qelm-divisibility: ta có thể dời một nghiệm xuống theo các bước $\Delta$ cho tới khi nghiệm ấy ở gần cận dưới lớn nhất. Trong một mô hình không chuẩn, việc này có thể cần vô hạn bước, và chứng minh nhảy tới đó ngay lập tức nhờ tiên đề 3.

::: theorem thm:qelm-presburger (Khử lượng từ cho các số nguyên với phép cộng)
Lý thuyết $T_{\mathbb{Z}}$ có tính chất khử lượng từ trong $\mathcal{L}_{\mathbb{Z}}$, và có một chương trình tìm được các công thức không có lượng từ.
:::

::: proof
Theo @lem:dfn-qe-one, ta khử $\exists x$ khỏi một công thức $\exists x \, \psi$, trong đó $\psi$ là một hội các literal. Ta đưa $\psi$ về dạng của bổ đề.

*Các phủ định.* Vì $1$ là phần tử dương nhỏ nhất, $\neg (s < t)$ tương đương với $t < s + 1$. Công thức $s = t$ tương đương với $s < t + 1 \wedge t < s + 1$, và $\neg (s = t)$ tương đương với $s < t \vee t < s$. Sau bước này, chỉ các công thức $D_m(s)$ có thể có phủ định đứng trước.

*Một hệ số.* Gom các hạng tử chứa $x$. Bây giờ mỗi công thức nguyên tử có $x$ có dạng $t < kx$, $kx < t$ hoặc $D_m(kx + t)$ với một số nguyên $k \geq 1$. Với dạng cuối cùng, ta dùng việc $D_m(-s)$ tương đương với $D_m(s)$. Gọi $l$ là bội chung nhỏ nhất của tất cả các $k$. Trong một nhóm có thứ tự, $s < t$ đúng khi và chỉ khi $js < jt$, với $j \geq 1$. Tương tự, $D_m(s)$ đúng khi và chỉ khi $D_{jm}(js)$ đúng, vì $js = jmz$ kéo theo $s = mz$. Với $j = l / k$, mỗi công thức nhận hệ số $l$.

*Không còn hệ số.* Bây giờ $x$ chỉ xuất hiện trong $lx$. Vậy $\exists x \, \psi$ tương đương với $\exists x \, (\psi' \wedge D_l(x))$, trong đó $\psi'$ có $x$ ở chỗ của $lx$. Với $l = 1$, ta bỏ $D_l(x)$.

@lem:qelm-test-points cho ta một công thức không có $\exists x$. Ta bỏ các dấu trừ như ở trên. Mọi bước là các phép viết lại hữu hạn, nên một chương trình thực hiện được các bước ấy.
:::

::: corollary cor:qelm-presburger-complete (Lý thuyết của các số nguyên với phép cộng)
Lý thuyết $T_{\mathbb{Z}}$ đầy đủ, nên các hệ quả của lý thuyết này đúng là các câu của $\mathcal{L}_{\mathbb{Z}}$ đúng trong $\mathbb{Z}$. Có một chương trình quyết định một câu của $\mathcal{L}_{\mathbb{Z}}$ có đúng trong $\mathbb{Z}$ hay không.
:::

::: proof
Cho $\mathfrak{G}$ là một mô hình. Ánh xạ $k \mapsto k \cdot 1$ từ $\mathbb{Z}$ tới $\mathfrak{G}$ bảo toàn $+$, $0$, $1$ và $<$. Nếu $k$ chia hết cho $n$, thì $D_n(k \cdot 1)$ đúng. Nếu $k = nq + r$ với $0 < r < n$, thì $k \cdot 1$ có số dư $r$, khác $0$, nên $D_n(k \cdot 1)$ sai. Vậy $\mathbb{Z}$ nhúng được vào mỗi mô hình, và $T_{\mathbb{Z}}$ đầy đủ theo @prop:qelm-complete. Một câu không có lượng từ nói về các số $k \cdot 1$, và một chương trình tính được chân trị của câu ấy trong $\mathbb{Z}$. Khẳng định thứ hai suy ra từ @rem:qelm-decision.
:::

## Các tập số nguyên định nghĩa được

::: proposition prop:qelm-integer-sets (Các tập con định nghĩa được của tập các số nguyên)
Một tập $X \subseteq \mathbb{Z}$ là *tuần hoàn ở hai đầu* nếu có $N \geq 0$ và $p \geq 1$ sao cho $x \in X \iff x + p \in X$ với mọi $x > N$ và với mọi $x < -N - p$. Các tập định nghĩa được trong $\mathbb{Z}$ với tham số, trong ngôn ngữ $\mathcal{L}_{\mathbb{Z}}$, đúng là các tập tuần hoàn ở hai đầu.
:::

::: proof
Cho $\theta(x)$ là một công thức không có lượng từ, có tham số, định nghĩa $X$. Một công thức nguyên tử không chứa vị từ $D_m$ nào thì có chân trị không đổi trên $x > N$ và trên $x < -N$ với một $N$ nào đó. Một công thức nguyên tử $D_m(kx + b)$ có chu kỳ $m$. Lấy một $N$ chung, và cho $p$ là tích của tất cả các $m$. Ngược lại, một tập tuần hoàn ở hai đầu là hợp của một tập hữu hạn, của hữu hạn tập $\{x > N : x \equiv r \pmod p\}$, và của hữu hạn tập $\{x < -N : x \equiv r \pmod p\}$. Mỗi tập trong số đó định nghĩa được.
:::

@fig:qelm-periodic cho thấy một tập như vậy.

::: figure fig:qelm-periodic {fig=f8-qelm-periodic width=0.95}
Tập các số nguyên $x$ thỏa mãn $(x < -3 \wedge D_3(x)) \vee x = -2 \vee x = 1 \vee x = 2 \vee (5 < x \wedge \neg D_2(x))$, vẽ từ $-18$ tới $18$. Tập này có chu kỳ $6$ ở cả hai phía, với các quy luật khác nhau, và không có quy luật ở giữa. Hình vẽ cho thấy một phần của trục số vô hạn.
:::

Tập các số chính phương không định nghĩa được, vì khoảng cách giữa các số này tăng dần.

::: example ex:qelm-integers-without-names (Đầy đủ theo mô hình mà không có tính chất khử lượng từ)
Bỏ các vị từ $D_n$ và lấy lý thuyết $T$ của $(\mathbb{Z}, +, <, 0, 1)$. Công thức $D_n(x)$ tương đương với $\exists y \, (x = ny)$. Theo tiên đề 3 và tính duy nhất của số dư, phủ định của công thức này tương đương với $\exists y \, (x = ny + 1 \vee \dots \vee x = ny + (n - 1))$. Cả hai là công thức tồn tại. Lý thuyết $T_{\mathbb{Z}}$ có tính chất khử lượng từ, nên đầy đủ theo mô hình, và $T$ đầy đủ theo mô hình theo @prop:qelm-drop-names. Nhưng $T$ không có tính chất khử lượng từ, vì tập các số chẵn không được định nghĩa bởi công thức không có lượng từ nào (@exr:qelm-even).
:::

## Số học Presburger

F2 định nghĩa số học Presburger $\mathsf{Pr}$ trong ngôn ngữ $\{0, S, +, <\}$ bằng các tiên đề cho các số tự nhiên và quy nạp cho mọi công thức (@def:pa-presburger). F2 đã phát biểu mà không chứng minh rằng $\mathsf{Pr}$ đầy đủ. Bây giờ ta chứng minh được điều này. Ý tưởng là mỗi mô hình của $\mathsf{Pr}$ là phần không âm của một mô hình của $T_{\mathbb{Z}}$.

::: corollary cor:qelm-pr-complete (Số học Presburger đầy đủ)
Lý thuyết $\mathsf{Pr}$ đầy đủ. Có một chương trình quyết định những câu nào của $\{0, S, +, <\}$ đúng trong $\mathbb{N}$.
:::

::: proof
Cho $\mathfrak{N}$ là một mô hình của $\mathsf{Pr}$. Sau @def:pa-presburger, F2 chỉ ra rằng các luật của phép cộng, các luật của thứ tự và phép chia cho mỗi số chuẩn đúng trong $\mathfrak{N}$. Vậy $+$ có tính giao hoán và kết hợp với phần tử trung hòa $0$, $x + z = y + z$ kéo theo $x = y$, thứ tự là tuyến tính với phần tử nhỏ nhất $0$, và $x < y$ đúng khi và chỉ khi $x + z = y$ với một $z \neq 0$ nào đó. Hơn nữa, $S(x) = x + S(0)$, và $S(0)$ là phần tử nhỏ nhất nằm trên $0$.

*Nhóm.* Trên các cặp trong $N^2$, cho $(a, b) \sim (a', b')$ có nghĩa là $a + b' = a' + b$. Các lớp tạo thành một nhóm abel $G$, giống như $\mathbb{Z}$ được dựng từ $\mathbb{N}$, với $(a, b) + (a', b') = (a + a', b + b')$. Ta viết lớp của $(a, b)$ là $a - b$, và đồng nhất $a \in N$ với $a - 0$. Cho $a - b < a' - b'$ có nghĩa là $a + b' < a' + b$. Đây là một thứ tự tuyến tính tương thích với phép cộng. Một phần tử $a - b \geq 0$ thỏa mãn $b \leq a$, nên $a = b + z$ và $a - b = z \in N$. Vậy $N$ là tập các phần tử $\geq 0$ của $G$. Với $1 = S(0)$, tiên đề 2 đúng. Với tiên đề 3, chia $a + (n - 1) b$ cho $n$ trong $\mathfrak{N}$: ta được $nq + r$ với $0 \leq r < n$. Khi đó $a - b = n (q - b) + r$. Định nghĩa $D_n$ theo tiên đề 4. Vậy $G$ là một mô hình của $T_{\mathbb{Z}}$.

*Các câu.* Với một công thức $\varphi$ của $\{0, S, +, <\}$, gọi $\varphi^+$ là công thức của $\mathcal{L}_{\mathbb{Z}}$ có $t + 1$ thay cho $S(t)$, trong đó mỗi lượng từ $\exists y$ hoặc $\forall y$ chỉ chạy trên các $y \geq 0$. Bằng quy nạp theo $\varphi$, với một bộ $a$ trong $N$, ta có $\mathfrak{N} \models \varphi(a)$ khi và chỉ khi $G \models \varphi^+(a)$. Với một câu $\sigma$ và mô hình $\mathbb{N}$, có nhóm tương ứng là $\mathbb{Z}$, ta được: $\mathbb{N} \models \sigma$ khi và chỉ khi $\mathbb{Z} \models \sigma^+$. Theo @cor:qelm-presburger-complete, $G$ và $\mathbb{Z}$ thỏa mãn cùng các câu như nhau. Vậy $\mathfrak{N} \models \sigma$ khi và chỉ khi $\mathbb{N} \models \sigma$. Do đó $\mathsf{Pr}$ đầy đủ, và chương trình cho $\sigma^+$ quyết định $\sigma$.
:::

Kết quả này chứng minh @thm:pa-presburger-complete. Chứng minh cũng cho ta phép khử mà F2 đã dùng trong @prop:dfn-presburger-periodic. Trong F2, các quan hệ đồng dư $x \equiv_m y$ thuộc ngôn ngữ. Trong $\varphi^+$, ta viết $D_m(s + (m - 1) t)$ cho $s \equiv_m t$, với $t + 1$ thay cho $S(t)$ như trước. Với một công thức $\varphi$ của ngôn ngữ ấy, $\varphi^+$ tương đương modulo $T_{\mathbb{Z}}$ với một công thức $\theta$ không có lượng từ của $\mathcal{L}_{\mathbb{Z}}$. Các hạng thức của $\theta$ không có dấu trừ, nên giá trị của chúng tại các phần tử của $N$ nằm trong $N$, và $D_m(t)$ nói rằng $t \equiv_m 0$. Vậy $\theta$ là một công thức không có lượng từ của F2, tương đương với $\varphi$ trong mỗi mô hình của $\mathsf{Pr}$.

::: check chk:qelm-presburger

1. Với $a = 5$, tìm số nguyên $b$ nhỏ nhất sao cho $\exists x \, (a < 2x \wedge 3x < b)$ đúng trong $\mathbb{Z}$.
2. Áp dụng @lem:qelm-test-points cho $\exists x \, (x < y \wedge D_2(x))$. Tập $B$ là gì, và kết quả là gì?
3. Lấy nhóm $\mathbb{Z}^2$ với thứ tự từ điển và $1 = (0, 1)$. Những tiên đề nào trong các tiên đề 1 đến 3 đúng? Điều gì thay đổi với $\mathbb{Q} \times \mathbb{Z}$?
:::
