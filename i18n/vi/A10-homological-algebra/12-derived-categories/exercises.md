---
title: "Bài tập"
source: content/A10-homological-algebra/12-derived-categories/exercises.md
source_hash: "0a10fdfa"
translator: agent
reviewed_by: ""
---

::: exercise exr:dcat-vector-spaces {level=1}
Cho $k$ là một trường. Những phức không gian vectơ nào là vật không trong $\mathsf{D}(k)$, và những phức nào trong số chúng là vật không trong $\mathsf{K}(k)$? Tìm $\operatorname{Hom}_{\mathsf{D}(k)}(k, k[n])$ với mọi $n$.
:::

::: exercise exr:dcat-order-three {level=1}
Tìm $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(\mathbb{Z}/3, \mathbb{Z}/3[n])$ với mọi $n$. Viết các phần tử với $n = 1$ thành các mái, và tìm các nón của chúng.
:::

::: exercise exr:dcat-resolution {level=1}
Cho $\varepsilon\colon P \to A$ là một giải thức xạ ảnh. Viết nghịch đảo của $Q(\varepsilon)$ thành một mái. Với những $A$ nào thì nó là $Q(g)$ với một cấu xạ phức $g\colon A \to P$?
:::

::: exercise exr:dcat-truncation {level=1}
Cho $X$ là phức $A \xrightarrow{f} B$ ở các bậc $0$ và $1$. Viết tam giác @eq:dcat-truncation của $X$ với $n = 0$. $X$ là gì trong $\mathsf{D}(\mathcal{A})$ nếu $f$ là đơn cấu, và là gì nếu $f$ là toàn cấu?
:::

::: exercise exr:dcat-semisimple {level=2}
Cho mọi dãy khớp ngắn trong phạm trù abel $\mathcal{A}$ đều chẻ ra. Chỉ ra rằng $X \cong \bigoplus_i H^i(X)[-i]$ ngay trong $\mathsf{K}(\mathcal{A})$, và $X \mapsto (H^i(X))_i$ là một tương đương từ $\mathsf{D}^b(\mathcal{A})$ đến phạm trù các họ vật $(A^i)_{i \in \mathbb{Z}}$ mà chỉ hữu hạn vật trong đó khác $0$.
:::

::: exercise exr:dcat-invisible {level=2}
Tìm một cấu xạ trong $\mathsf{D}(k[x])$ khác $0$ nhưng bằng $0$ trên đối đồng điều. Viết nó thành một mái, và tìm nón của nó.
:::

::: exercise exr:dcat-k-projective-lift {level=2}
Cho $P$ là một phức K-xạ ảnh và cho $s\colon X \to Y$ là một tựa đẳng cấu. Chỉ ra rằng với mọi $f\colon P \to Y$ trong $\mathsf{K}(R)$ có đúng một $g\colon P \to X$ trong $\mathsf{K}(R)$ với $sg = f$. Chỉ ra thêm rằng tính chất này với mọi $s$ đặc trưng cho các phức K-xạ ảnh.
:::

::: exercise exr:dcat-perfect-groups {level=2}
Cho $X$ là một phức nhóm abel với $H^0(X) = \mathbb{Z} \oplus \mathbb{Z}/6$, $H^3(X) = \mathbb{Z}/4$ và không có đối đồng điều nào khác. Cho một phức bị chặn gồm các nhóm tự do hữu hạn sinh đẳng cấu với $X$ trong $\mathsf{D}(\mathsf{Ab})$. Tìm $\operatorname{Hom}(X, X[n])$ với $n = 3$ và $n = 4$.
:::

::: exercise exr:dcat-projectives {level=2}
Cho $\mathcal{A}$ có đủ vật xạ ảnh. Phát biểu đối ngẫu của @thm:dcat-injectives cho $\mathsf{D}^-(\mathcal{A})$, và chứng minh nó từ định lý đó hoặc chứng minh trực tiếp.
:::

::: exercise exr:dcat-extension-sign {level=2}
Cho $\xi$ là mở rộng $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$. Viết cấu xạ $h\colon \mathbb{Z}/n \to \mathbb{Z}[1]$ của nó thành một mái trái bằng một giải thức tự do, và thành một mái phải bằng $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$. So sánh cả hai với $c(\xi)$.
:::

::: exercise exr:dcat-not-abelian {level=3}
Chỉ ra rằng $\mathsf{D}(\mathsf{Ab})$ không là một phạm trù abel. (Gợi ý: trong một phạm trù abel, cấu xạ $2\colon \mathbb{Z} \to \mathbb{Z}$ là một toàn cấu rồi đến một đơn cấu. Dùng @prop:tria-mono-splits.)
:::

::: exercise exr:dcat-one-variable {level=3}
Cho $k$ là một trường và $R = k[x]$.

1. Chỉ ra rằng mọi vật của $\mathsf{D}^b(R)$ có đối đồng điều hữu hạn sinh là một tổng trực tiếp hữu hạn của các môđun cyclic đã dịch chuyển $R/(f)[n]$.
2. Tìm $\operatorname{Hom}(R/(x^a), R/(x^b)[n])$ với $a, b \geq 1$ và mọi $n$.
3. Tìm nón của mọi cấu xạ $k \to R/(x^2)[1]$, trong đó $x$ tác động lên $k$ như $0$.
:::

::: exercise exr:dcat-standard {level=3}
Chứng minh rằng cặp chuẩn là một t-cấu trúc trên $\mathsf{D}(\mathcal{A})$. (Gợi ý: với tính chất 1, lấy một mái $X \leftarrow W \to Y$ và dùng các phép cắt cụt của $W$ và $Y$.)
:::

::: exercise exr:dcat-tilt {level=3}
Chứng minh @prop:dcat-tilt. (Gợi ý: với tính chất 3, lấy phức con $A \subseteq X$ với $A^i = X^i$ khi $i < 0$, với nghịch ảnh của $tH^0(X)$ trong $Z^0(X)$ làm $A^0$, và với $A^i = 0$ khi $i > 0$.)
:::

::: exercise exr:dcat-reconstruction {level=4 source=bondalorlov2001}
Khi nào một phạm trù dẫn xuất xác định không gian? Cho $\mathcal{T}$ là một phạm trù tam giác $k$-tuyến tính có các nhóm cấu xạ hữu hạn chiều. Một *hàm tử Serre* là một tương đương $S$ của $\mathcal{T}$ cùng với các đẳng cấu tự nhiên $\operatorname{Hom}(A, B) \cong \operatorname{Hom}(B, SA)^\ast$.

1. Chỉ ra rằng một hàm tử Serre là duy nhất sai khác đẳng cấu, và nó giao hoán với mọi tương đương $k$-tuyến tính, sai khác đẳng cấu.
2. Cho $\mathcal{T}$ là phạm trù các phức trên $k[x]$ có đối đồng điều toàn phần hữu hạn chiều. Phép dịch chuyển $1$ bước là một hàm tử Serre trên nó. Chỉ ra rằng các vật $P$ mà $\operatorname{Hom}(P, P)$ là một trường chính là các dịch chuyển của các môđun $k[x]/(p)$ với $p$ bất khả quy.
3. Dự án. Bondal và Orlov chứng minh rằng một đa tạp xạ ảnh trơn có lớp chính tắc hoặc lớp phản chính tắc dồi dào thì dựng lại được từ phạm trù dẫn xuất các bó mạch lạc của nó. Đọc cách họ tìm các điểm bằng hàm tử Serre. Vì sao phương pháp này thất bại với một đường cong elliptic?
:::

::: exercise exr:dcat-generators {level=4 source=bondalvandenbergh2003}
Cần bao nhiêu nón? Cho $\mathcal{T}$ là một phạm trù tam giác. Với một vật $G$, cho $\langle G \rangle_1$ gồm các hạng tử trực tiếp của các tổng hữu hạn các dịch chuyển của $G$. Cho $\langle G \rangle_{n+1}$ gồm các hạng tử trực tiếp của các vật $X$ trong các tam giác phân biệt $A \to X \to B \to A[1]$ với $A \in \langle G \rangle_n$ và $B \in \langle G \rangle_1$. Vật $G$ là một *vật sinh mạnh* nếu $\langle G \rangle_n = \mathcal{T}$ với một $n$ nào đó.

1. Chỉ ra rằng $R$ sinh ra $\mathsf{D}(R)$ theo nghĩa của @def:tria-compact.
2. Cho $R$ là di truyền và Noether trái. Chỉ ra rằng $\langle R \rangle_2 = \mathsf{D}^b(\mathsf{mod}_R)$.
3. Dự án. Bondal và Van den Bergh chỉ ra rằng phạm trù dẫn xuất bị chặn của các bó mạch lạc trên một đa tạp trơn có một vật sinh mạnh. Đọc điều họ suy ra cho các hàm tử đối đồng điều. So sánh với @thm:tria-brown.
:::

::: exercise exr:dcat-two-terms {level=2 compute=true}
Xét các phức $P^0 \to P^1$ gồm các môđun tự do trên $\mathbb{Z}/4$, ở các bậc $0$ và $1$, có hạng không quá $2$. Tìm các lớp đẳng cấu của chúng trong $\mathsf{D}(\mathbb{Z}/4)$ bằng một chương trình đưa mỗi ma trận về một dạng chuẩn. Có bao nhiêu lớp? Có bao nhiêu lớp mà $P^0$ và $P^1$ đều có hạng $2$?
:::

::: exercise exr:dcat-lean-localization {level=1 lean=true}
Mathlib có phạm trù dẫn xuất của một phạm trù abel `C` là `DerivedCategory C`, với hàm tử `DerivedCategory.Q` từ các phức. Chứng minh rằng nó gửi một tựa đẳng cấu đến một đẳng cấu.

```lean
import Mathlib

open CategoryTheory

universe w v u

example {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{w} C]
    {K L : CochainComplex C ℤ} (f : K ⟶ L) [QuasiIso f] :
    IsIso (DerivedCategory.Q.map f) := by
  sorry
```
:::

::: lean exr:dcat-lean-localization
:::
