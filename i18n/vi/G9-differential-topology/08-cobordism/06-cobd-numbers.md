---
title: "Các số phát hiện"
source: content/G9-differential-topology/08-cobordism/06-cobd-numbers.md
source_hash: "5f0c419d"
translator: agent
reviewed_by: ""
---

Làm thế nào để chứng tỏ rằng một đa tạp không phải là biên? Ta không thể xét hết mọi đa tạp compact $W$. Ta cần một số bằng $0$ với mỗi biên. Mục này có hai số như vậy với chứng minh đầy đủ: đặc trưng Euler modulo $2$, và ký số.

## Đặc trưng Euler modulo 2

::: proposition prop:cobd-euler (Đặc trưng Euler modulo 2) {lean="none: Mathlib không có quan hệ cobordism"}
Nếu một đa tạp đóng $M$ là biên thì $\chi(M)$ chẵn. Vậy $[M] \mapsto \chi(M) \bmod 2$ là một đồng cấu vành được xác định tốt $\mathfrak{N}_* \to \mathbb{Z}/2$.
:::

::: proof
Cho $M = \partial W$ với $W$ compact. Nếu $\dim M$ lẻ thì $\chi(M) = 0$ (@prop:pdual-odd-euler). Nếu $\dim M$ chẵn thì $\chi(M) = 2\chi(W)$ theo @eq:hndl-euler-boundary. Đặc trưng Euler có tính cộng đối với các hợp rời. Nếu $M$ và $M'$ cobordant với nhau thì $M \sqcup M'$ là biên, nên $\chi(M) + \chi(M')$ chẵn. Các đa tạp đóng có kiểu đồng luân của các phức CW hữu hạn (@thm:mrse-cw). Vậy với một tích, $\chi(M \times N) = \chi(M)\chi(N)$ theo @thm:cup-kunneth với hệ số trong $\mathbb{R}$.
:::

Phẫu thuật cũng cho thấy điều này: theo @eq:cobd-surgery-euler, mỗi phẫu thuật làm $\chi$ thay đổi một lượng bằng $0$ hoặc $\pm 2$. @exr:cobd-double cho một chứng minh thứ ba, với đa tạp nhân đôi của $W$.

::: example ex:cobd-rp-even (Các không gian xạ ảnh không phải là biên)
Ta có $\chi(\mathbb{R}P^{2k}) = 1$ và $\chi(\mathbb{C}P^{2k}) = 2k + 1$, và một tích của các không gian như vậy cũng có đặc trưng Euler lẻ. Vậy không có không gian nào trong số đó là biên. Nói riêng, $\mathfrak{N}_n \neq 0$ với mỗi $n$ chẵn. Với $k = 1$, đây là bước cuối cùng của @prop:cobd-low.
:::

Số này không thấy được mọi thứ. $\mathbb{R}P^4$ và $\mathbb{R}P^2 \times \mathbb{R}P^2$ đều có $\chi = 1$, nhưng chúng không cobordant với nhau (@exr:cobd-rp4).

## Ký số

Cho $M$ là một đa tạp đóng có định hướng với số chiều $n = 4k$, trong đó $k \geq 0$. Dạng
$$ Q_M(x, y) = \langle x \smile y, [M] \rangle , \qquad x, y \in H^{2k}(M; \mathbb{R}) , $$ {#eq:cobd-form}
là đối xứng, vì $2k$ chẵn, và không suy biến theo @thm:pdual-pairing. Nếu $M$ không liên thông thì nó là tổng trực giao của các dạng của các thành phần. **Ký số của đa tạp** $M$ là ký số $\sigma(M) = n_+ - n_-$ của dạng này, tức là số các bình phương dương trừ đi số các bình phương âm. Trong @def:form-signature, từ này chỉ cặp $(n_+, n_-)$, còn ở đây nó chỉ hiệu của hai số. Với $n = 0$, ký số là tổng các dấu của các điểm. Nếu $4$ không chia hết $n$, ta đặt $\sigma(M) = 0$, và ta cũng đặt $\sigma(\emptyset) = 0$.

::: lemma lem:cobd-half (Một nửa không gian là đẳng hướng) {lean="none: Mathlib có sigPos và sigNeg cho một dạng toàn phương, nhưng không có khẳng định nào về một không gian con đẳng hướng có số chiều bằng một nửa; khẳng định cho số chiều của một phần xác định dương và một phần xác định âm là bài tập Lean của chương này"}
Cho $Q$ là một dạng song tuyến tính đối xứng không suy biến trên một không gian vectơ thực $V$ có số chiều $2r$. Nếu có một không gian con $L$ có số chiều $r$ sao cho $Q(x, y) = 0$ với mọi $x, y \in L$ thì ký số của $Q$ bằng $0$.
:::

::: proof
Cho $V = P \oplus N$ với $Q$ xác định dương trên $P$ và xác định âm trên $N$. Một vectơ trong $L \cap P$ có $Q(x, x) = 0$, nên nó bằng $0$. Vậy $\dim L + \dim P \leq 2r$, nên $\dim P \leq r$. Theo cùng cách đó, $\dim N \leq r$. Tổng của hai số chiều bằng $2r$, nên $\dim P = \dim N = r$.
:::

::: theorem thm:cobd-signature (Ký số là một bất biến của cobordism) {lean="none: Mathlib không có lớp cơ bản và không có ký số của một đa tạp"}
Cho $M$, $M'$ và $N$ là các đa tạp đóng có định hướng.

1. $\sigma(M \sqcup M') = \sigma(M) + \sigma(M')$ khi $\dim M = \dim M'$, và $\sigma(-M) = -\sigma(M)$.
2. Nếu $M$ là biên có định hướng của một đa tạp compact có định hướng thì $\sigma(M) = 0$.
3. $\sigma(M \times N) = \sigma(M) \, \sigma(N)$.

Vậy $\sigma \colon \Omega_* \to \mathbb{Z}$ là một đồng cấu vành.
:::

Phần 1 suy ra từ định nghĩa, vì $[-M] = -[M]$. Phần cốt lõi là phần 2. @fig:cobd-half cho thấy ý tưởng của nó: các lớp mở rộng được lên $W$ chiếm một nửa đối đồng điều ở bậc giữa.

::: figure fig:cobd-half {fig=g9-cobd-half width=0.9}
(a) Dạng của $S^2 \times S^2$ là $2xy$ trên $\mathbb{R}^2$. Nó dương trong phần tô màu. Đường thẳng $L$ đến từ $W = D^3 \times S^2$. Nó nằm giữa phần dương và phần âm, nên số hướng dương bằng số hướng âm. (b) Dạng của $\mathbb{C}P^2 \sqcup \mathbb{C}P^2$ là $x^2 + y^2$. Không có đường thẳng nào đẳng hướng, nên không tồn tại $W$ có định hướng.
:::

::: proof (Phần 2)
Cho $M = \partial W$, $\dim M = 4k$, và đặt $p = 2k$. Với $k = 0$, khẳng định là @eq:oint-sum-zero, nên ta giả sử $k \geq 1$. Mọi đối đồng điều đều có hệ số thực. Cho $i \colon M \to W$ là phép bao hàm, và đặt
$$ L = i^* H^p(W) \subseteq H^p(M) . $$

*$L$ là đẳng hướng.* Theo định lý de Rham, ta biểu diễn hai lớp của $H^p(W)$ bằng các dạng đóng $\omega$ và $\omega'$ trên $W$. Theo định lý Stokes,
$$ Q_M(i^*[\omega], i^*[\omega']) = \int_{\partial W} \omega \wedge \omega' = \int_W d(\omega \wedge \omega') = 0 . $$ {#eq:cobd-stokes}

*$L$ có số chiều bằng một nửa.* Xét dãy khớp dài của cặp $(W, M)$. Ta cắt nó tại $H^p(M)$:
$$ 0 \to H^0(W, M) \to H^0(W) \to H^0(M) \to \dots \to H^p(W, M) \to H^p(W) \to L \to 0 , $$ {#eq:cobd-left}
$$ 0 \to H^p(M)/L \to H^{p+1}(W, M) \to H^{p+1}(W) \to \dots \to H^{4k+1}(W, M) \to H^{4k+1}(W) \to 0 . $$ {#eq:cobd-right}
Cả hai dãy đều khớp, vì $L$ là ảnh của $H^p(W)$, và do đó là hạt nhân của ánh xạ tiếp theo. Theo @thm:hndl-duality và @thm:coh-uct, các số chiều thực thỏa mãn
$$ \dim H^j(W, M) = \dim H^{4k+1-j}(W) , \qquad \dim H^j(M) = \dim H^{4k-j}(M) . $$
Vậy dãy thứ hai, đọc từ phải sang trái, có cùng các số chiều với dãy thứ nhất: $H^{4k+1}(W)$ ứng với $H^0(W, M)$, $H^{4k+1}(W, M)$ ứng với $H^0(W)$, $H^{4k}(M)$ ứng với $H^0(M)$, và cứ như thế, cho đến $H^{p+1}(W, M)$, ứng với $H^p(W)$. Trong một dãy khớp, tổng đan dấu của các số chiều bằng $0$, nên số chiều cuối cùng được xác định bởi các số chiều khác. Vậy $\dim L = \dim H^p(M)/L$, tức là $\dim H^p(M) = 2 \dim L$. Bây giờ @lem:cobd-half cho $\sigma(M) = 0$.
:::

::: proof (Phần 3)
Đặt $m = \dim M$ và $n = \dim N$. Nếu $4$ không chia hết $m + n$ thì cả hai vế đều bằng $0$. Giả sử $m + n = 4k$. Theo @thm:mrse-cw và @thm:cup-kunneth, với hệ số thực,
$$ H^{2k}(M \times N) = \bigoplus_i A_i , \qquad A_i = H^i(M) \otimes H^{2k-i}(N) . $$
Tích của $a \otimes b \in A_i$ và $a' \otimes b' \in A_j$ là $\pm (a \smile a') \otimes (b \smile b')$. Ở bậc cao nhất, tích này bằng $0$ trừ khi $i + j = m$. Vậy dạng này là một tổng trực giao của các phần $A_i \oplus A_{m-i}$ với $i < m/2$ và, khi $m$ chẵn, của phần $A_{m/2}$. Mọi phần này đều không suy biến. Trong loại thứ nhất, $A_i$ là đẳng hướng, và $\dim A_i = \dim A_{m-i}$ theo đối ngẫu trên $M$ và $N$. Vậy các phần này có ký số $0$ theo @lem:cobd-half. Nếu $m$ lẻ thì không có phần nào khác, và ta cũng có $\sigma(M)\sigma(N) = 0$.

Giả sử $m$ chẵn. Khi đó $n$ chẵn, và trên $A_{m/2} = H^{m/2}(M) \otimes H^{n/2}(N)$, dạng này là $\pm Q_M \otimes Q_N$ với dấu $(-1)^{(m/2)(n/2)}$. Giả sử $4$ chia hết $m$ và $n$. Khi đó dấu là $+$. Trong các cơ sở làm chéo hóa $Q_M$ và $Q_N$, tích tensor có dạng chéo với các phần tử là các tích của các phần tử chéo. Vậy ký số là tích $\sigma(M)\sigma(N)$. Trong trường hợp còn lại, $m \equiv n \equiv 2$ modulo $4$. Khi đó $Q_M$ và $Q_N$ là các dạng thay phiên. Theo dạng chuẩn tắc của các dạng thay phiên (@thm:form-symplectic-basis), có một không gian con đẳng hướng $L' \subset H^{m/2}(M)$ có số chiều bằng một nửa. Vậy $L' \otimes H^{n/2}(N)$ là đẳng hướng và có số chiều bằng một nửa, và ký số bằng $0$, như khẳng định.
:::

::: example ex:cobd-cp2 (Mặt phẳng xạ ảnh trên các số phức)
Không gian $H^2(\mathbb{C}P^2; \mathbb{R})$ có cơ sở $a$ với $\langle a \smile a, [\mathbb{C}P^2] \rangle = 1$, nên $\sigma(\mathbb{C}P^2) = 1$. Theo cùng cách đó, $\sigma(\mathbb{C}P^{2k}) = 1$ với mọi $k$. Vậy $\mathbb{C}P^{2k}$ có cấp vô hạn trong $\Omega_{4k}$. Đặc trưng Euler của nó lẻ, nên nó cũng không phải là biên khi ta bỏ qua định hướng. Với $S^2 \times S^2$, ma trận của dạng là $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ với ký số $0$, và quả thật $S^2 \times S^2$ là biên của $D^3 \times S^2$.
:::

Hai số của mục này có liên hệ với nhau. *Với mỗi đa tạp đóng có định hướng $M$ có số chiều $4k$, ta có $\chi(M) \equiv \sigma(M)$ modulo $2$.* Theo đối ngẫu, các số Betti $b_i$ và $b_{4k-i}$ bằng nhau, nên $\chi(M) \equiv b_{2k}$. Ký số là hiệu của hai số có tổng bằng $b_{2k}$.

Trong số chiều 4, ký số quyết định mọi thứ. Theo phần 3 của @thm:cobd-ring, $\Omega_4$ được sinh bởi $[\mathbb{C}P^2]$, và $\sigma(\mathbb{C}P^2) = 1$. Vậy $[M] = \sigma(M) [\mathbb{C}P^2]$, và *một 4-đa tạp đóng có định hướng là biên của một 5-đa tạp compact có định hướng khi và chỉ khi ký số của nó bằng $0$*.

## Các số đặc trưng

Trong số chiều 8, ký số là không đủ: $\mathbb{C}P^4$ và $\mathbb{C}P^2 \times \mathbb{C}P^2$ đều có $\sigma = 1$, nhưng theo @thm:cobd-ring, các lớp của chúng độc lập với nhau. Còn có những số nào khác? Phép dựng của Thom cho ta biết phải tìm ở đâu. Một đa tạp đóng $M^n \subset \mathbb{R}^{n+k}$ có ánh xạ $\nu \colon M \to \mathrm{Gr}(k, \mathbb{R}^N)$ vào đa tạp Grassmann. Mỗi lớp $c \in H^n(\mathrm{Gr}; \mathbb{Z}/2)$ cho một số $\langle \nu^* c, [M] \rangle \in \mathbb{Z}/2$. Nếu $M = \partial W$ thì ánh xạ $\nu$ mở rộng được lên $W$, như ta đã thấy trong chứng minh của @thm:cobd-thom. Vậy $\nu^*c$ là hạn chế của một lớp của $W$, và số này bằng $0$. Đó là các *số đặc trưng* của $M$.

G11 xây dựng các lớp được nói đến ở đây. Với mỗi phân thớ vectơ $E \to B$, có các *lớp Stiefel-Whitney* $w_i(E) \in H^i(B; \mathbb{Z}/2)$ và các *lớp Pontryagin* $p_i(E) \in H^{4i}(B; \mathbb{Z})$. Khi $E = TM$, ta viết $w_i(M)$ và $p_i(M)$. Lớp $w_1(M)$ là đặc trưng định hướng: giá trị của nó trên một vòng là $1$ nếu vòng này đảo ngược định hướng. Một tích của các lớp $w_i(M)$ có tổng các bậc bằng $n = \dim M$ có một giá trị trên $[M]$, gọi là một *số Stiefel-Whitney*. Một tích của các lớp $p_i(M)$ có tổng các bậc bằng $n = 4k$ cho một *số Pontryagin*. Ví dụ, $w_n(M)$ có giá trị $\chi(M) \bmod 2$.

::: theorem thm:cobd-numbers (Các số đặc trưng quyết định: Thom và Wall, phát biểu không chứng minh) {lean="none: Mathlib không có lớp đặc trưng của các phân thớ vectơ"}
1. Hai đa tạp đóng có cùng số chiều cobordant với nhau khi và chỉ khi chúng có cùng các số Stiefel-Whitney.
2. Hai đa tạp đóng có định hướng có cùng số chiều cobordant có định hướng với nhau khi và chỉ khi chúng có cùng các số Stiefel-Whitney và cùng các số Pontryagin.
:::

Phần 1 có trong [@thom1954]. Phần 2 là kết quả chính của [@wall1960b]. Theo @thm:cobd-signature, ký số là một đồng cấu $\Omega_{4k} \to \mathbb{Z}$, nên nó phải là một tổ hợp hữu tỉ của các số Pontryagin. Với $k = 1$ và $k = 2$, tổ hợp này là
$$ \sigma(M^4) = \tfrac{1}{3} \langle p_1, [M] \rangle , \qquad \sigma(M^8) = \tfrac{1}{45} \langle 7p_2 - p_1^2, [M] \rangle . $$ {#eq:cobd-l-genus}
Đây là định lý ký số của Hirzebruch trong các số chiều thấp [@milnorstasheff1974, Mục 19]. Các mẫu số có một hệ quả. Một 8-đa tạp trơn đóng với $\sigma = 8$ và $p_1 = 0$ sẽ có $7p_2 = 360$ trên $[M]$, mà $360$ không phải là một bội của $7$. Vậy không có đa tạp nào như thế. Nhưng Chương 10 xây dựng một 8-đa tạp có biên thuộc loại này từ dạng $E_8$, và mâu thuẫn trên phát hiện ra một mặt cầu có số chiều $7$ không vi phôi với $S^7$.

::: check chk:cobd-numbers
1. Cho $M$ là một đa tạp đóng có định hướng, có số chiều $4k$ và có một vi phôi đảo ngược định hướng. $\sigma(M)$ bằng bao nhiêu? Điều này cho biết gì về $\mathbb{C}P^2$?
2. Hãy tìm $\sigma$ và $\chi$ của $\mathbb{C}P^2 \mathbin{\#} \mathbb{C}P^2 \mathbin{\#} (-\mathbb{C}P^2)$. Đa tạp này có là biên không, khi có định hướng hoặc khi không có định hướng?
3. Chứng minh của phần 2 của @thm:cobd-signature dùng giả thiết $W$ có định hướng ở chỗ nào?
:::
