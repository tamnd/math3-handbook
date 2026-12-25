---
title: Định lý cơ bản cho các mở rộng vô hạn
source: content/A5-galois-theory/12-infinite-galois/04-igal-fundamental.md
source_hash: "769feaec"
translator: agent
reviewed_by: ""
---

Với một mở rộng Galois hữu hạn, @thm:ftgt-fundamental cho tương ứng giữa mọi nhóm con và mọi trường trung gian. Với một mở rộng vô hạn, có quá nhiều nhóm con. Nhóm con $\langle\operatorname{Fr}\rangle$ của $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$ chỉ cố định $\mathbb{F}_p$, giống như cả nhóm. Định lý Krull nói rằng các nhóm con đóng mới là các nhóm con đúng để đếm.

## Định lý

::: theorem thm:igal-fundamental (Định lý cơ bản của lý thuyết Galois vô hạn)
Cho $L/K$ là Galois với $L$ đếm được, và cho $G = \operatorname{Gal}(L/K)$ với tôpô Krull.

1. Với mọi nhóm con $H$ của $G$, $\operatorname{Gal}(L/L^H) = \overline{H}$.
2. Các ánh xạ $F \mapsto \operatorname{Gal}(L/F)$ và $H \mapsto L^H$ là các song ánh ngược nhau giữa các trường trung gian của $L/K$ và các nhóm con đóng của $G$. Chúng đảo ngược quan hệ bao hàm.
3. $F/K$ hữu hạn khi và chỉ khi $\operatorname{Gal}(L/F)$ mở, và khi đó $[G : \operatorname{Gal}(L/F)] = [F : K]$.
4. $F/K$ là Galois khi và chỉ khi $\operatorname{Gal}(L/F)$ chuẩn tắc trong $G$, và khi đó phép thu hẹp cho $G/\operatorname{Gal}(L/F) \cong \operatorname{Gal}(F/K)$.
:::

::: proof
Bước A: $L^{\operatorname{Gal}(L/F)} = F$ với mọi trường trung gian $F$. Mỗi phần tử của $F$ đều được cố định. Cho $\alpha \in L$ với $\alpha \notin F$. Mở rộng $L/F$ là Galois, vì đa thức tối tiểu của một phần tử trên $F$ chia hết đa thức tối tiểu của nó trên $K$. Theo @prop:igal-finite-pieces trên $F$, $\alpha$ nằm trong một mở rộng Galois hữu hạn $M$ của $F$ bên trong $L$. Theo @thm:ftgt-fundamental, trường cố định của $\operatorname{Gal}(M/F)$ là $F$, nên có $\tau \in \operatorname{Gal}(M/F)$ làm di chuyển $\alpha$. Theo @prop:igal-extend, $\tau$ mở rộng được thành một $\sigma \in G$ nào đó. Khi đó $\sigma$ cố định $F$ và làm di chuyển $\alpha$.

Phần 1. Nhóm $\operatorname{Gal}(L/L^H)$ chứa $H$ và đóng theo @prop:igal-closed-open, nên nó chứa $\overline{H}$. Ngược lại, cho $\sigma$ cố định $L^H$, và cho $E \in \mathcal{E}$. Trường cố định của $H|_E$ trong $E$ là $E \cap L^H$, mà $\sigma$ cố định trường này. Theo @thm:ftgt-fundamental cho $E/K$, $\sigma|_E \in H|_E$. Điều này đúng với mọi $E$, nên $\sigma \in \overline{H}$.

Phần 2. Theo @prop:igal-closed-open, $\operatorname{Gal}(L/F)$ đóng, và Bước A cho $L^{\operatorname{Gal}(L/F)} = F$. Với $H$ đóng, phần 1 cho $\operatorname{Gal}(L/L^H) = H$. Cả hai ánh xạ đều đảo ngược quan hệ bao hàm.

Phần 3. Cho $F/K$ hữu hạn, chẳng hạn $F = K(\alpha_1, \dots, \alpha_r)$. Theo @prop:igal-finite-pieces, có một $E \in \mathcal{E}$ chứa $F$. Khi đó $N_E \subseteq \operatorname{Gal}(L/F)$, nên nhóm này mở. Phép thu hẹp lên $E$ là toàn ánh lên $\operatorname{Gal}(E/K)$ theo @prop:igal-extend, và nó ánh xạ $\operatorname{Gal}(L/F)$ lên $\operatorname{Gal}(E/F)$ theo cùng kết quả đó trên $F$. Hạt nhân $N_E$ nằm trong $\operatorname{Gal}(L/F)$. Vậy chỉ số là $[\operatorname{Gal}(E/K) : \operatorname{Gal}(E/F)] = [F : K]$ theo @thm:ftgt-fundamental. Ngược lại, nếu $\operatorname{Gal}(L/F) \supseteq N_E$ thì Bước A cho $F \subseteq L^{N_E} = E$, nên $F/K$ hữu hạn.

Phần 4. Nếu $F/K$ chuẩn tắc thì mỗi $\sigma \in G$ ánh xạ mỗi $\alpha \in F$ tới một nghiệm của $m_\alpha$, mà nghiệm này nằm trong $F$. Vậy $\sigma(F) \subseteq F$, và tương tự $\sigma^{-1}(F) \subseteq F$, nên $\sigma(F) = F$. Khi đó $\sigma\operatorname{Gal}(L/F)\sigma^{-1} = \operatorname{Gal}(L/\sigma(F)) = \operatorname{Gal}(L/F)$. Ngược lại, nếu nhóm con này chuẩn tắc thì $\operatorname{Gal}(L/\sigma(F)) = \operatorname{Gal}(L/F)$, và $\sigma(F) = F$ theo Bước A. Cho $\alpha \in F$ và cho $\beta \in L$ là một nghiệm của $m_\alpha$. Theo @thm:splf-extension, có một đồng cấu $K(\alpha) \to L$ với $\alpha \mapsto \beta$. Nó mở rộng được thành một $\sigma \in G$ nào đó, nên $\beta = \sigma(\alpha) \in F$. Vậy $F/K$ chuẩn tắc, và tách được vì $L/K$ tách được. Phép thu hẹp $G \to \operatorname{Gal}(F/K)$ có hạt nhân $\operatorname{Gal}(L/F)$, và nó là toàn ánh theo @prop:igal-extend.
:::

::: lean thm:igal-fundamental
:::

Với một mở rộng hữu hạn, mọi nhóm con đều đóng, vì mọi tập con của một nhóm hữu hạn $G$ đều mở: lấy $E = L$. Vậy với $L$ đếm được, định lý này bao hàm @thm:ftgt-fundamental. Mathlib chứng minh định lý cho mọi mở rộng Galois, đếm được hay không, dưới tên `InfiniteGalois.IntermediateFieldEquivClosedSubgroup`.

## Các trường con của bao đóng đại số của một trường hữu hạn

Lấy $L = \overline{\mathbb{F}}_p$ và $G = \widehat{\mathbb{Z}}$. Các nhóm con mở là các $n\widehat{\mathbb{Z}}$, và phần 3 cho $n\widehat{\mathbb{Z}}$ tương ứng với $\mathbb{F}_{p^n}$ (@fig:igal-lattices). Mỗi nhóm con đều chuẩn tắc, nên mỗi trường con đều Galois trên $\mathbb{F}_p$, với nhóm $\widehat{\mathbb{Z}}/n\widehat{\mathbb{Z}} \cong \mathbb{Z}/n$.

::: figure fig:igal-lattices {fig=a5-igal-lattices width=0.95}
Một phần của tương ứng cho $\overline{\mathbb{F}}_p/\mathbb{F}_p$. Bên trái: các nhóm con mở $n\widehat{\mathbb{Z}}$ của $\widehat{\mathbb{Z}}$ với $n \mid 12$, với $\{0\}$ ở trên cùng, và nhóm con trù mật $\mathbb{Z} = \langle\operatorname{Fr}\rangle$ bên cạnh $\widehat{\mathbb{Z}}$. Bên phải: các trường $\mathbb{F}_{p^n}$ ở cùng các vị trí, với $\overline{\mathbb{F}}_p$ ở trên cùng. Các nhóm con $\mathbb{Z}$ và $\widehat{\mathbb{Z}}$ có cùng trường cố định $\mathbb{F}_p$, và chỉ $\widehat{\mathbb{Z}}$ là đóng.
:::

Các trường con vô hạn đến từ các nhóm con đóng có chỉ số vô hạn. Gọi $\sigma_e$ là tự đẳng cấu của @ex:igal-not-power. Nó cố định $x \in \mathbb{F}_{p^n}$ khi và chỉ khi $x^{p^{e_n}} = x$, tức là khi $x \in \mathbb{F}_{p^d}$ với $d = \gcd(e_n, n)$. Với $n = 2^j m$ và $m$ lẻ, $e_n$ chia hết cho $2^j$ và nguyên tố cùng nhau với $m$, nên $d = 2^j$. Vậy trường cố định của $\langle\sigma_e\rangle$ là
$$ \mathbb{F}_{p^{2^\infty}} = \bigcup_{j \geq 0} \mathbb{F}_{p^{2^j}} . $$
Theo phần 1, nhóm của nó là bao đóng của $\langle\sigma_e\rangle$. Trong tích của @prop:igal-zhat-product, bao đóng này là $\{0\} \times \prod_{\ell \text{ lẻ}} \mathbb{Z}_\ell$. Nhóm thương $\operatorname{Gal}(\mathbb{F}_{p^{2^\infty}}/\mathbb{F}_p)$ của nó là $\mathbb{Z}_2$.

Mọi trường con $F$ là hợp của các $\mathbb{F}_{p^n}$ mà nó chứa. Tập các số $n$ này đóng với phép lấy ước và với phép lấy bội chung nhỏ nhất. Nó được xác định bằng cách cho, với mỗi số nguyên tố $\ell$, lũy thừa $\ell^k$ lớn nhất trong nó, cho phép $k = \infty$. Steinitz đã mô tả các trường con của $\overline{\mathbb{F}}_p$ theo cách này vào năm 1910 (@exr:igal-steinitz). Có không đếm được các trường con như vậy, mỗi trường con ứng với một cách chọn các số mũ.

::: check chk:igal-fundamental
1. Nhóm con đóng nào của $\widehat{\mathbb{Z}}$ cố định $\mathbb{F}_{p^6}$? Chỉ số của nó là bao nhiêu?
2. $\mathbb{F}_{p^{2^\infty}}$ có Galois trên $\mathbb{F}_p$ không? Nó có Galois trên $\mathbb{F}_{p^2}$ không?
3. Các nhóm con $\langle\operatorname{Fr}\rangle$ và $\widehat{\mathbb{Z}}$ có cùng trường cố định. Phần nào của định lý giải thích điều này?
:::
