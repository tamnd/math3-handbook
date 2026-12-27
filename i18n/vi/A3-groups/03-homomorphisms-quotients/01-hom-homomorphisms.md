---
title: Đồng cấu
source: content/A3-groups/03-homomorphisms-quotients/01-hom-homomorphisms.md
source_hash: "00fa17cb"
translator: agent
reviewed_by: ""
---

Rút gọn các số $0, 1, \dots, 11$ modulo 4. Tổng của hai số modulo 12, rút gọn modulo 4, bằng tổng của các số đã rút gọn modulo 4, vì 4 chia hết 12. Vậy phép rút gọn chuyển phép cộng của $\mathbb{Z}/12$ thành phép cộng của $\mathbb{Z}/4$. Nó không phải là đơn ánh: ba số đi tới mỗi lớp, và @fig:hom-fibres cho thấy bốn nhóm ba số. Một ánh xạ giữa các nhóm chuyển tích thành tích là một đồng cấu, và các phần tử mà nó đưa tới phần tử đơn vị cho ta biết nó quên đi bao nhiêu.

::: figure fig:hom-fibres {fig=a3-hom-fibres width=0.75}
Phép rút gọn $\mathbb{Z}/12 \to \mathbb{Z}/4$, $a \mapsto a \bmod 4$. Mười hai phần tử chia thành bốn cột, mỗi cột ba phần tử, mỗi cột nằm trên một phần tử của $\mathbb{Z}/4$. Cột nằm trên $0$ là hạt nhân $\{0, 4, 8\}$, và các cột còn lại là các lớp kề của nó.
:::

## Các ánh xạ tôn trọng phép nhân

::: definition def:hom-homomorphism (Đồng cấu)
Cho $G$ và $H$ là các nhóm. Một **đồng cấu** từ $G$ tới $H$ là một ánh xạ $\varphi : G \to H$ với
$$ \varphi(ab) = \varphi(a)\,\varphi(b) \quad \text{với mọi } a, b \in G . $$
Tích $ab$ ở vế trái là tích của $G$, và tích ở vế phải là tích của $H$.
:::

::: lean def:hom-homomorphism
:::

Một [[group-isomorphism|đẳng cấu nhóm]] (@def:grp-isomorphism) là một đồng cấu đồng thời là một song ánh. Một đồng cấu không nhất thiết là đơn ánh hay toàn ánh. Trong một nhóm viết với $+$, quy tắc có dạng $\varphi(a + b) = \varphi(a) + \varphi(b)$, và nó có thể trộn hai cách viết, như trong $\varphi(a + b) = \varphi(a)\varphi(b)$.

::: example ex:hom-examples (Các đồng cấu)
1. Định thức [[determinant]] $\det : \mathrm{GL}_n(\mathbb{R}) \to \mathbb{R}^{\times}$ là một đồng cấu tới các số thực khác không với phép nhân, vì $\det(AB) = \det A \det B$ (@thm:det-product).
2. Dấu $\operatorname{sgn} : S_n \to \{1, -1\}$ là một đồng cấu. Ở @sec:grp-permutations ta đã thấy các ma trận hoán vị thỏa mãn $M_\sigma M_\tau = M_{\sigma\tau}$, và A1 đã tìm ra $\det M_\sigma = \operatorname{sgn} \sigma$ (@thm:det-formula). Vậy $\operatorname{sgn}(\sigma\tau) = \det(M_\sigma M_\tau) = \operatorname{sgn} \sigma \operatorname{sgn} \tau$.
3. Hàm mũ $x \mapsto e^x$ là một đồng cấu từ $(\mathbb{R}, +)$ tới các số thực dương với phép nhân, vì $e^{x + y} = e^x e^y$.
4. Phép rút gọn $a \mapsto a \bmod n$ là một đồng cấu từ $\mathbb{Z}$ tới $\mathbb{Z}/n$. Nếu $m$ chia hết $n$, phép rút gọn modulo $m$ là một đồng cấu từ $\mathbb{Z}/n$ tới $\mathbb{Z}/m$, như với $\mathbb{Z}/12 \to \mathbb{Z}/4$ ở trên.
5. Với một phần tử $g$ của một nhóm $G$, ánh xạ $k \mapsto g^k$ là một đồng cấu từ $(\mathbb{Z}, +)$ tới $G$, vì $g^{k + l} = g^k g^l$ (@prop:grp-exponent-laws).
6. Ánh xạ đưa mọi phần tử của $G$ tới phần tử đơn vị của $H$ là đồng cấu tầm thường. Nếu $K$ là một nhóm con của $G$, phép nhúng $K \to G$ là một đồng cấu.
:::

Phần lớn các ánh xạ không phải là đồng cấu. Ánh xạ $x \mapsto x + 1$ trên $\mathbb{Z}$ không phải, vì $(a + b) + 1 \neq (a + 1) + (b + 1)$. Ánh xạ $x \mapsto x^2$ trên $S_3$ không phải: với $a = (1\ 2)$ và $b = (1\ 3)$ ta có $(ab)^2 = (1\ 3\ 2)^2 = (1\ 2\ 3)$, nhưng $a^2 b^2 = e$.

::: proposition prop:hom-basic (Các tính chất đầu tiên)
Cho $\varphi : G \to H$ là một đồng cấu. Khi đó:

1. $\varphi(e) = e$;
2. $\varphi(g^{-1}) = \varphi(g)^{-1}$, và $\varphi(g^k) = \varphi(g)^k$ với mọi số nguyên $k$;
3. nếu $g$ có cấp hữu hạn $m$ thì cấp của $\varphi(g)$ chia hết $m$;
4. nếu $\psi : H \to K$ là một đồng cấu khác thì $\psi \circ \varphi$ là một đồng cấu.
:::

::: proof
1. $\varphi(e) = \varphi(ee) = \varphi(e)\varphi(e)$, và giản ước $\varphi(e)$ cho $e = \varphi(e)$.
2. $\varphi(g)\varphi(g^{-1}) = \varphi(gg^{-1}) = \varphi(e) = e$, nên $\varphi(g^{-1})$ là nghịch đảo của $\varphi(g)$. Với $k \geq 0$, quy tắc $\varphi(g^k) = \varphi(g)^k$ suy ra bằng quy nạp theo $k$, và với $k < 0$ nó suy ra từ trường hợp $-k$ và quy tắc cho nghịch đảo.
3. $\varphi(g)^m = \varphi(g^m) = \varphi(e) = e$, nên cấp của $\varphi(g)$ chia hết $m$ (@prop:grp-order-divides).
4. $\psi(\varphi(ab)) = \psi(\varphi(a)\varphi(b)) = \psi(\varphi(a))\,\psi(\varphi(b))$.
:::

::: lean prop:hom-basic
:::

Phần 3 loại bỏ nhiều ánh xạ cùng lúc. Một đồng cấu từ $\mathbb{Z}/3$ tới $\mathbb{Z}/4$ đưa $1$ tới một phần tử có cấp chia hết cả 3 và 4. Vậy nó đưa $1$ tới $0$, và nó là đồng cấu tầm thường.

## Hạt nhân và ảnh

::: definition def:hom-kernel (Hạt nhân và ảnh)
Cho $\varphi : G \to H$ là một đồng cấu. **Hạt nhân** của $\varphi$ là tập
$$ \ker \varphi = \{ g \in G : \varphi(g) = e \} , $$
và [ảnh]{.idx} của $\varphi$ là tập $\operatorname{im} \varphi = \{ \varphi(g) : g \in G \}$.
:::

::: lean def:hom-kernel
:::

Đây chính là [[kernel|hạt nhân]] và [[image|ảnh]] của một ánh xạ tuyến tính trong A1, với phần tử đơn vị $e$ của $H$ thay cho vectơ không.

::: proposition prop:hom-kernel-image (Hạt nhân và ảnh là các nhóm con)
Hạt nhân của một đồng cấu $\varphi : G \to H$ là một nhóm con của $G$, và ảnh của nó là một nhóm con của $H$.
:::

::: proof
Ta dùng phép kiểm tra của @prop:cos-subgroup-test. Cả hai tập đều chứa $e$, theo @prop:hom-basic. Nếu $a$ và $b$ nằm trong hạt nhân thì $\varphi(ab^{-1}) = \varphi(a)\varphi(b)^{-1} = e$, nên $ab^{-1}$ nằm trong hạt nhân. Nếu $\varphi(a)$ và $\varphi(b)$ nằm trong ảnh thì $\varphi(a)\varphi(b)^{-1} = \varphi(ab^{-1})$ nằm trong ảnh.
:::

::: lean prop:hom-kernel-image
:::

::: proposition prop:hom-injective-kernel (Đơn ánh khi và chỉ khi hạt nhân tầm thường)
Cho $\varphi : G \to H$ là một đồng cấu và cho $a, b \in G$. Khi đó $\varphi(a) = \varphi(b)$ khi và chỉ khi $a^{-1}b \in \ker \varphi$. Vậy thớ của $\varphi$ trên $\varphi(a)$ là lớp kề trái $a \ker \varphi$, và $\varphi$ là đơn ánh khi và chỉ khi $\ker \varphi = \{e\}$.
:::

::: proof
$\varphi(a) = \varphi(b)$ đúng khi và chỉ khi $e = \varphi(a)^{-1}\varphi(b) = \varphi(a^{-1}b)$. Theo @prop:cos-cosets-partition, các phần tử $b$ với $a^{-1}b$ thuộc $K = \ker \varphi$ là các phần tử của $aK$. Nếu $K = \{e\}$ thì mỗi thớ $aK = \{a\}$ có một phần tử, nên $\varphi$ là đơn ánh. Nếu $\varphi$ là đơn ánh thì chỉ có $e$ đi tới $e$, nên $K = \{e\}$.
:::

::: lean prop:hom-injective-kernel
:::

Vậy một đồng cấu dán lại với nhau các phần tử của mỗi lớp kề của hạt nhân của nó, và không dán gì khác. Với một nhóm hữu hạn $G$, mỗi thớ có $|\ker \varphi|$ phần tử (@prop:cos-coset-size), và có một thớ cho mỗi phần tử của ảnh. Vậy
$$ |G| = |\ker \varphi| \cdot |\operatorname{im} \varphi| . $$ {#eq:hom-count}
Trong @fig:hom-fibres, $12 = 3 \cdot 4$.

::: example ex:hom-kernels (Các hạt nhân)
1. Hạt nhân của $\det$ trên $\mathrm{GL}_n(\mathbb{R})$ là $\mathrm{SL}_n(\mathbb{R})$, các ma trận có định thức 1. Ảnh là toàn bộ $\mathbb{R}^{\times}$, vì $\det \operatorname{diag}(c, 1, \dots, 1) = c$.
2. Hạt nhân của $\operatorname{sgn}$ là tập các hoán vị chẵn, ký hiệu $A_n$. Chương 6 nghiên cứu nó. Với $n \geq 2$ ảnh là $\{1, -1\}$, nên theo @eq:hom-count $|A_n| = n!/2$.
3. Hạt nhân của $\exp$ là $\{0\}$, nên $\exp$ là đơn ánh; nó là một đẳng cấu lên các số thực dương.
4. Hạt nhân của phép rút gọn $\mathbb{Z} \to \mathbb{Z}/n$ là $n\mathbb{Z}$.
5. Hạt nhân của $k \mapsto g^k$ là $m\mathbb{Z}$ nếu $g$ có cấp $m$, và là $\{0\}$ nếu $g$ có cấp vô hạn. Ảnh của nó là $\langle g \rangle$.
:::

::: check chk:hom-homomorphisms
1. Ánh xạ $x \mapsto 2x$ có phải là một đồng cấu từ $\mathbb{Z}$ tới $\mathbb{Z}$ không? Hạt nhân và ảnh của nó là gì?
2. Ánh xạ $A \mapsto A^{\mathsf T}$ có phải là một đồng cấu từ $\mathrm{GL}_2(\mathbb{R})$ tới chính nó không?
3. Hãy tìm hạt nhân của phép rút gọn $\mathbb{Z}/18 \to \mathbb{Z}/6$, và kiểm tra @eq:hom-count.
4. Tại sao không có đồng cấu nào từ $\mathbb{Z}/6$ lên $\mathbb{Z}/4$?
:::
