---
title: Đóng và cứng
source: content/F14-monoidal-categories/06-rigid-categories/04-rgpv-closed.md
source_hash: "9382e739"
translator: agent
reviewed_by: ""
---

Các ánh xạ tuyến tính từ $V$ đến $W$ lập thành một không gian vectơ, và trong trường hợp hữu hạn chiều, không gian này là $W \otimes V^*$. Khi có đối ngẫu, mỗi hom trong là một tích như vậy.

## Hom trong

::: proposition prop:rgpv-rigid-closed (Phạm trù cứng là đóng)
Cho $\mathcal{C}$ là một phạm trù monoidal trong đó mỗi vật có một vật đối ngẫu trái. Khi đó $\mathcal{C}$ là một phạm trù monoidal đóng với $[X, Z] = Z \otimes X^*$ và phép lấy giá trị $1_Z \otimes \operatorname{ev}_X \colon [X, Z] \otimes X \to Z$.
:::

::: proof
Theo @thm:rgpv-dual-adjunction, $- \otimes X^*$ là liên hợp phải của $- \otimes X$ với đối đơn vị $1_Z \otimes \operatorname{ev}_X$. Đây chính là @def:mcc-closed.
:::

Điều ngược lại sai. Phạm trù các tập hợp là đóng với $[X, Z] = \operatorname{Map}(X, Z)$, nhưng chỉ các tập hợp có một phần tử mới có đối ngẫu.

## Tính khớp

Tích tensor của các môđun là khớp phải, và nói chung không khớp trái. Một vật đối ngẫu ở đúng phía cho ta nửa còn thiếu.

::: proposition prop:rgpv-exact (Đối ngẫu làm cho tích tensor là khớp)
Cho $\mathcal{C}$ là một phạm trù abel với một cấu trúc monoidal sao cho $\otimes$ là cộng tính theo mỗi biến.

1. Nếu $X$ có một vật đối ngẫu trái thì $- \otimes X$ là khớp phải và $X \otimes -$ là khớp trái.
2. Nếu $X$ có một vật đối ngẫu phải thì $- \otimes X$ là khớp trái và $X \otimes -$ là khớp phải.
3. Nếu $\mathcal{C}$ là cứng thì $\otimes$ là khớp theo mỗi biến. Ngoài ra, $X \mapsto X^*$ là khớp: một dãy khớp ngắn $0 \to A \to B \to C \to 0$ cho một dãy khớp ngắn $0 \to C^* \to B^* \to A^* \to 0$.
:::

::: proof
*Phần 1 và 2.* Một liên hợp trái là khớp phải và một liên hợp phải là khớp trái (@prop:abc-adjoint-exact). Nếu $X$ có một vật đối ngẫu trái thì theo @thm:rgpv-dual-adjunction, $- \otimes X$ là một liên hợp trái và $X \otimes -$ là một liên hợp phải. Nếu $X$ có một vật đối ngẫu phải thì theo ảnh gương, $X \otimes -$ là một liên hợp trái và $- \otimes X$ là một liên hợp phải.

*Phần 3.* Khẳng định thứ nhất là phần 1 và phần 2 gộp lại. Hàm tử $D \colon \mathcal{C}^{\mathrm{op}} \to \mathcal{C}$ với $D(X) = X^*$ và $D(f) = f^*$ là đầy đủ và trung thành theo phần 2 của @prop:rgpv-mates. Mỗi vật $Y$ đẳng cấu với $({}^*Y)^*$. Vậy $D$ là một tương đương (@thm:eqv-criterion). Theo @eq:rgpv-mate, nó là cộng tính. Một tương đương vừa là liên hợp trái vừa là liên hợp phải, nên $D$ là khớp. Dãy $0 \to C \to B \to A \to 0$ là một dãy khớp ngắn của $\mathcal{C}^{\mathrm{op}}$, và $D$ đưa nó đến dãy đã nêu.
:::

Đối với $\mathsf{Mod}_R$ và một môđun xạ ảnh hữu hạn sinh, đây là một phần của @prop:injf-projective-flat, tức là một môđun như vậy là phẳng.

::: definition def:rgpv-tensor-category (Phạm trù tensor)
Cho $K$ là một trường. Một **phạm trù tensor** trên $K$ là một phạm trù abel, đồng thời là một phạm trù monoidal tuyến tính cứng trên $K$ với $\operatorname{End}(I) = K$, trong đó mỗi vật có độ dài hữu hạn và mỗi không gian $\operatorname{Hom}(X, Y)$ là hữu hạn chiều.
:::

Một vật có độ dài hữu hạn nếu có một cận cho độ dài $n$ của các xích $0 = X_0 \subsetneq X_1 \subsetneq \dots \subsetneq X_n = X$ gồm các vật con. Một ví dụ là $\operatorname{Rep}_K(G)$, trong đó $V^*$ là biểu diễn đối ngẫu (@exr:rgpv-representation). Một ví dụ khác là phạm trù các vật hữu hạn chiều của $\mathsf{Vect}_K(G, \omega)$. Mỗi đường thẳng trong đó là khả nghịch nên có đối ngẫu (@exr:rgpv-invertible), và một tổng trực tiếp hữu hạn của các vật có đối ngẫu thì có đối ngẫu.

## Vật đơn vị là vật đơn

Trong một phạm trù tensor, $\operatorname{End}(I)$ là một trường. Đây là một điều kiện đặt lên một vành, nhưng nó nói rằng $I$ không có vật con nào ngoài $0$ và $I$.

::: proposition prop:rgpv-unit-simple (Vật đơn vị là vật đơn)
Cho $\mathcal{C}$ là một phạm trù monoidal cứng, đồng thời là phạm trù abel, với $\otimes$ cộng tính theo mỗi biến. Nếu $\operatorname{End}(I)$ là một trường thì $I$ là một vật đơn.
:::

::: proof
Vì $1_I \neq 0$ nên $I \neq 0$. Cho $i \colon U \to I$ là một đơn cấu với đối hạt nhân $q \colon I \to V$. Kế hoạch như sau. Ta chứng minh rằng một vật con $U$ của $I$ với $U \otimes U = 0$ thì bằng $0$. Sau đó ta chẻ $I$ thành $U$ và một phần bù. Cách chẻ này là một lũy đẳng của một trường. Ta dùng việc $\otimes$ là khớp theo mỗi biến (@prop:rgpv-exact).

*Bước 1: nếu $U \otimes U = 0$ thì $U = 0$.* Cấu xạ $q \otimes 1_U \colon U \to V \otimes U$ là một toàn cấu, và $1_V \otimes i \colon V \otimes U \to V$ là một đơn cấu. Hợp thành của chúng là $q \otimes i = q \circ i = 0$. Vậy $V \otimes U = 0$. Theo dãy khớp $U \otimes U \to U \to V \otimes U \to 0$, cấu xạ $i \otimes 1_U \colon U \otimes U \to U$ là một toàn cấu. Nếu nguồn của nó là $0$ thì $U = 0$.

*Bước 2: phần bù.* Đối tác $i^* \colon I \to U^*$ là một toàn cấu theo phần 3 của @prop:rgpv-exact. Cho $n \colon N \to I$ là hạt nhân của nó. Ta khẳng định rằng $U \otimes N = 0$. Trước hết,
$$ (n \otimes 1_{U^*}) \circ (1_N \otimes i^*) = n \otimes i^* = i^* \circ n = 0 , $$
và $n \otimes 1_{U^*}$ là một đơn cấu, nên $1_N \otimes i^* = 0$. Theo @eq:rgpv-slide, $i^* = (i \otimes 1_{U^*}) \circ \operatorname{coev}_U$. Vậy $1_N \otimes i^*$ là ảnh của $1_N \otimes i \colon N \otimes U \to N$ qua song ánh @eq:rgpv-bend-right. Do đó $1_N \otimes i = 0$. Đây là một đơn cấu, nên $N \otimes U = 0$. Bây giờ $i \otimes n = i \circ (1_U \otimes n)$ là một đơn cấu từ $W = U \otimes N$ đến $I$, và $W \otimes W = U \otimes (N \otimes U) \otimes N = 0$. Theo bước 1 cho $W$, ta được $W = 0$.

*Bước 3: cách chẻ.* Theo bước 2 và dãy khớp $0 \to U \otimes N \to U \to U \otimes U^* \to 0$, cấu xạ $j = 1_U \otimes i^* \colon U \to U \otimes U^*$ là một đẳng cấu. Ta so sánh nó với $\operatorname{coev}_U \circ i$:
$$ (i \otimes 1_{U^*}) \circ \operatorname{coev}_U \circ i = i^* \circ i = i \otimes i^* = (i \otimes 1_{U^*}) \circ j . $$
Vì $i \otimes 1_{U^*}$ là một đơn cấu nên $\operatorname{coev}_U \circ i = j$. Đặt $p = j^{-1} \circ \operatorname{coev}_U \colon I \to U$. Khi đó $p \circ i = 1_U$, nên $i p$ là một lũy đẳng của $\operatorname{End}(I)$. Trong một trường, nó bằng $0$ hoặc $1$. Nếu $i p = 0$ thì $i = i p i = 0$ và $U = 0$. Nếu $i p = 1$ thì $i$ là một toàn cấu và $U = I$.
:::

Giả thiết về $\operatorname{End}(I)$ là cần thiết. Với một tích của hai trường $K \times K$, các môđun hữu hạn sinh lập thành một phạm trù abel cứng, và vật đơn vị $K \times K$ là một tổng của hai môđun đơn.

::: corollary cor:rgpv-faithful (Hàm tử khớp tới các không gian là trung thành)
Cho $\mathcal{C}$ như trong @prop:rgpv-unit-simple, và cho $F \colon \mathcal{C} \to \mathsf{Vect}_K$ là một hàm tử monoidal mạnh và khớp, trong đó $K$ là một trường nào đó. Khi đó mỗi $F(X)$ là hữu hạn chiều, $F(X) \neq 0$ khi $X \neq 0$, và $F$ là trung thành.
:::

::: proof
Theo @prop:rgpv-functor-dual, $F(X)$ có một vật đối ngẫu trái, nên theo @thm:rgpv-dualizable-modules nó là hữu hạn chiều. Cho $X \neq 0$. Nếu $\operatorname{ev}_X$ bằng $0$ thì $1_X = 0$ theo @eq:rgpv-zigzag. Vậy $\operatorname{ev}_X \neq 0$, và nó là một toàn cấu vì $I$ là vật đơn. Hàm tử khớp $F$ bảo toàn các toàn cấu, nên $F(X^*) \otimes F(X) \to F(I) \cong K$ là toàn ánh và $F(X) \neq 0$. Bây giờ cho $f \colon X \to Y$ khác không với ảnh $J \neq 0$. Theo tính khớp, ảnh của $F(f)$ đẳng cấu với $F(J) \neq 0$, nên $F(f) \neq 0$. Vì $F$ là cộng tính nên nó là trung thành.
:::

::: lemma lem:rgpv-length (Một hàm tử tới các không gian cho một cận trên của độ dài)
Cho $\mathcal{A}$ là một phạm trù abel và $F \colon \mathcal{A} \to \mathsf{Vect}_K$ là một hàm tử khớp và trung thành có các giá trị hữu hạn chiều. Khi đó mỗi vật $X$ có độ dài hữu hạn, và độ dài này không quá $\dim F(X)$.
:::

::: proof
Cho $0 = X_0 \subsetneq X_1 \subsetneq \dots \subsetneq X_n = X$ là một xích các vật con. Các thương $Q_k = X_k / X_{k-1}$ khác $0$, nên $1_{Q_k} \neq 0$, và $1_{F(Q_k)} \neq 0$ vì $F$ là trung thành. Theo tính khớp, $\dim F(X) = \sum_k \dim F(Q_k) \ge n$.
:::

## Vật sinh xạ ảnh

Khi nào một phạm trù abel là một phạm trù các môđun? Một vật $P$ của một phạm trù abel là *xạ ảnh* nếu $\operatorname{Hom}(P, -)$ là khớp, và nó là một *vật sinh* nếu $\operatorname{Hom}(P, -)$ là trung thành.

::: lemma lem:rgpv-generator (Vật sinh xạ ảnh)
Cho $\mathcal{A}$ là một phạm trù abel $K$-tuyến tính trong đó mọi không gian $\operatorname{Hom}(X, Y)$ là hữu hạn chiều. Cho $P$ là một vật sinh xạ ảnh và $A = \operatorname{End}(P)^{\mathrm{op}}$. Khi đó $H = \operatorname{Hom}(P, -)$ là một tương đương từ $\mathcal{A}$ đến phạm trù các $A$-môđun trái hữu hạn chiều.
:::

::: proof
Đại số $\operatorname{End}(P)$ tác động lên $H(Y)$ từ bên phải bởi $h \cdot a = h \circ a$. Vậy $H(Y)$ là một $A$-môđun trái hữu hạn chiều, và $H(P) = A$. Hàm tử $H$ là $K$-tuyến tính và khớp. Kế hoạch như sau. Ta cho mỗi vật một trình bày bằng các lũy thừa của $P$, rồi chuyển các khẳng định từ $P$ sang mọi vật.

*Trình bày.* Cho $h_1, \dots, h_n$ là một cơ sở của $H(Y)$, và cho $h \colon P^n \to Y$ là cấu xạ có các thành phần này. Cho $c \colon Y \to C$ là đối hạt nhân của nó. Mỗi $h' \in H(Y)$ là một tổ hợp tuyến tính của các $h_i$, nên $c \circ h' = 0$. Do đó $H(c) = 0$ và $c = 0$, vì $P$ là một vật sinh. Vậy $h$ là một toàn cấu. Ta làm như vậy với hạt nhân của $h$ và được một dãy khớp $P^m \to P^n \to Y \to 0$.

*Đầy đủ và trung thành trên các lũy thừa của $P$.* Một ánh xạ tuyến tính $\varphi \colon A \to H(Y)$ giữa các $A$-môđun được xác định bởi $g = \varphi(1_P)$, và $\varphi(a) = g \circ a = H(g)(a)$. Vậy $H \colon \operatorname{Hom}(P, Y) \to \operatorname{Hom}_A(H(P), H(Y))$ là một song ánh. Vì $H$ bảo toàn các tổng hữu hạn, điều này cũng đúng khi thay $P$ bằng $P^n$.

*Đầy đủ và trung thành.* Cho $P^m \to P^n \to Y \to 0$ là khớp và cho $Z$ là một vật. Vì $\operatorname{Hom}(-, Z)$ và $\operatorname{Hom}_A(-, H(Z))$ là khớp trái (@thm:abc-hom-left-exact) và $H$ là khớp, ta có hai hàng khớp
$$ \begin{array}{ccccccc} 0 & \to & \operatorname{Hom}(Y, Z) & \to & \operatorname{Hom}(P^n, Z) & \to & \operatorname{Hom}(P^m, Z) \\ & & \downarrow & & \downarrow & & \downarrow \\ 0 & \to & \operatorname{Hom}_A(H(Y), H(Z)) & \to & \operatorname{Hom}_A(H(P^n), H(Z)) & \to & \operatorname{Hom}_A(H(P^m), H(Z)) \end{array} $$
Các ánh xạ dọc được cho bởi $H$, và các hình vuông giao hoán. Ánh xạ dọc thứ hai và thứ ba là song ánh, nên chúng đồng nhất hai hạt nhân. Vậy ánh xạ dọc thứ nhất cũng là một song ánh.

*Mỗi môđun đều xuất hiện.* Cho $M$ là một $A$-môđun hữu hạn chiều. Một cơ sở của $M$ cho một toàn ánh $A^n \to M$. Hạt nhân của nó là hữu hạn chiều, nên $M$ là đối hạt nhân của một ánh xạ $A^m \to A^n$. Ánh xạ này là $H(g)$ với một $g \colon P^m \to P^n$ nào đó. Cho $Y$ là đối hạt nhân của $g$. Vì $H$ là khớp nên $H(Y) \cong M$. Bây giờ @thm:eqv-criterion cho khẳng định.
:::

Vành $A$ không duy nhất. Với các không gian hữu hạn chiều, $P = K$ cho $A = K$, còn $P = K^2$ cho $A = M_2(K)^{\mathrm{op}}$ với $W \mapsto W^2$.

::: check chk:rgpv-closed
1. Nửa nào của tính khớp của $V \otimes -$ cần vật đối ngẫu phải của $V$?
2. Cho $\mathcal{C}$ là phạm trù các nhóm abel hữu hạn sinh. Vì sao @prop:rgpv-unit-simple không áp dụng được cho nó?
3. Với những $n$ nào thì $K^n$ là một vật sinh xạ ảnh của phạm trù các không gian hữu hạn chiều?
:::
