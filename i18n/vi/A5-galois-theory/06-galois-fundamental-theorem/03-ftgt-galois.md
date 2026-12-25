---
title: Mở rộng Galois
source: content/A5-galois-theory/06-galois-fundamental-theorem/03-ftgt-galois.md
source_hash: "d21f6462"
translator: agent
reviewed_by: ""
---

Chương 4 đã chỉ ra rằng một mở rộng hữu hạn có đúng $[L : K]$ tự đẳng cấu khi nó chuẩn tắc và tách được (@prop:sepn-aut-equality). Với định lý Artin, ta có thể thêm hai điều kiện nữa vào danh sách, và cả bốn hóa ra nói cùng một điều.

::: definition def:ftgt-galois-extension (Mở rộng Galois)
Một mở rộng hữu hạn $L/K$ là một **mở rộng Galois**, hay $L$ là Galois trên $K$, khi nó chuẩn tắc và tách được.
:::

::: lean def:ftgt-galois-extension
:::

## Bốn điều kiện tương đương

::: theorem thm:ftgt-galois-equiv (Các đặc trưng hóa của mở rộng Galois)
Cho $L/K$ là một mở rộng hữu hạn và $G = \operatorname{Aut}(L/K)$. Các điều sau là tương đương.

- (a) $L$ là trường phân rã trên $K$ của một đa thức tách được.
- (b) $L/K$ chuẩn tắc và tách được, tức là Galois.
- (c) $\lvert G\rvert = [L : K]$.
- (d) $L^G = K$.
:::

::: proof
Ta chứng minh (a) ⇒ (c) ⇒ (d) ⇒ (b) ⇒ (a), chu trình của @fig:ftgt-galois-diamond.

(a) ⇒ (c). Các nghiệm của đa thức phân biệt, nên @thm:splf-aut-bound cho $\lvert G\rvert = [L : K]$.

(c) ⇒ (d). Đặt $F = L^G$. Khi đó $K \subseteq F$, và theo @thm:ftgt-artin, $[L : F] = \lvert G\rvert = [L : K]$. Theo công thức tháp, $[F : K] = 1$, nên $F = K$.

(d) ⇒ (b). Cho $\alpha \in L$, và cho $\alpha_1 = \alpha, \alpha_2, \dots, \alpha_r$ là các phần tử phân biệt của quỹ đạo $\{\sigma(\alpha) : \sigma \in G\}$ của nó. Đặt
$$ g = (x - \alpha_1)(x - \alpha_2)\cdots(x - \alpha_r) . $$
Mỗi $\sigma \in G$ hoán vị các $\alpha_i$, nên nó hoán vị các nhân tử của $g$ và giữ cố định các hệ số của nó. Vậy $g \in L^G[x] = K[x]$. Vì $g(\alpha) = 0$, đa thức tối tiểu $m_\alpha$ chia hết $g$. Mỗi $\alpha_i = \sigma(\alpha)$ là một nghiệm của $m_\alpha$ theo @prop:splf-roots-permuted, nên $g$ chia hết $m_\alpha$. Cả hai đều monic, nên $m_\alpha = g$. Nó có các nghiệm phân biệt, nên $\alpha$ tách được, và nó phân rã trên $L$. Điều này đúng với mọi $\alpha \in L$, nên $L/K$ tách được và chuẩn tắc.

(b) ⇒ (a). Viết $L = K(\alpha_1, \dots, \alpha_n)$, và cho $f$ là tích của các đa thức phân biệt trong số $m_{\alpha_1}, \dots, m_{\alpha_n}$. Mỗi nhân tử tách được, và hai đa thức bất khả quy monic phân biệt không có nghiệm chung, nên $f$ tách được. Mỗi nhân tử phân rã trên $L$ vì $L/K$ chuẩn tắc. Các nghiệm của $f$ bao gồm $\alpha_1, \dots, \alpha_n$, nên chúng sinh ra $L$ trên $K$. Vậy $L$ là một trường phân rã của $f$.
:::

::: lean thm:ftgt-galois-equiv
:::

::: figure fig:ftgt-galois-diamond {fig=a5-ftgt-galois-diamond width=0.95}
Bốn điều kiện của @thm:ftgt-galois-equiv và chu trình các phép kéo theo trong chứng minh của nó. Mỗi mũi tên dùng một kết quả trước đó. Cận trên của số tự đẳng cấu cho (a) ⇒ (c), và định lý Artin cho (c) ⇒ (d). Một tích trên một quỹ đạo cho (d) ⇒ (b), và tích các đa thức tối tiểu cho (b) ⇒ (a).
:::

Mỗi điều kiện có ích lợi riêng. Điều kiện (a) là cách các mở rộng Galois được dựng: lấy một đa thức có các nghiệm phân biệt và ghép chúng vào. Điều kiện (c) là một phép đếm, và dễ kiểm tra nhất trong các ví dụ. Điều kiện (d) nói rằng một phần tử được mọi tự đẳng cấu giữ cố định thì nằm trong $K$, đây là cách người ta chứng minh một số là hữu tỉ. Trong đặc số 0, mọi mở rộng đều tách được, nên ở đó “Galois” có nghĩa là “chuẩn tắc”.

Chứng minh của (d) ⇒ (b) cho nhiều hơn điều định lý phát biểu, và ta dùng nó thường xuyên.

::: proposition prop:ftgt-orbit-minpoly (Đa thức tối tiểu từ các quỹ đạo)
Cho $L/K$ là Galois với nhóm $G$, và $\alpha \in L$. Khi đó
$$ m_\alpha = \prod_{\beta}\,(x - \beta) , $$
trong đó $\beta$ chạy qua các phần tử phân biệt $\sigma(\alpha)$, $\sigma \in G$. Vậy bậc của $\alpha$ trên $K$ là kích thước quỹ đạo của nó, tức là $[G : G_\alpha]$ với nhóm con ổn định $G_\alpha = \{\sigma \in G : \sigma(\alpha) = \alpha\}$.
:::

::: proof
Phần thứ nhất là bước (d) ⇒ (b) ở trên, vì $L^G = K$. Phần thứ hai là định lý quỹ đạo-nhóm con ổn định (A3, @thm:act-orbit-stabilizer).
:::

::: lean prop:ftgt-orbit-minpoly
:::

Như vậy các liên hợp của $\alpha$ trên $K$, tức là các nghiệm của $m_\alpha$, là các ảnh của nó dưới nhóm Galois. Chẳng hạn, trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$, quỹ đạo của $\sqrt 2 + \sqrt 3$ dưới $V_4$ là $\{\pm\sqrt 2 \pm \sqrt 3\}$, gồm bốn phần tử, và tích của bốn nhân tử là $x^4 - 10x^2 + 1$.

## Ví dụ và phản ví dụ

::: example ex:ftgt-galois-examples (Những mở rộng nào là Galois)
1. Bốn mở rộng của @ex:ftgt-four-groups là Galois. Mỗi mở rộng là trường phân rã của một đa thức tách được: $(x^2 - 2)(x^2 - 3)$, $x^3 - 2$, $x^{p^n} - x$ và $x^7 - 1$.
2. Mọi mở rộng bậc 2 trong đặc số khác 2 là Galois. Nó là $K(\sqrt d)$, trường phân rã của $x^2 - d$, với các nghiệm $\pm\sqrt d$ phân biệt.
3. $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ không là Galois, và mỗi điều kiện đều cho thấy điều đó. Nó không chuẩn tắc. Nhóm của nó là tầm thường, có cấp $1 \neq 3$. Trường cố định của nhóm tầm thường là toàn bộ $\mathbb{Q}(\sqrt[3]{2})$, không phải $\mathbb{Q}$.
4. Cho $K = \mathbb{F}_p(t)$ và $L = K(\beta)$ với $\beta^p = t$, như trong @ex:sepn-xp-t. Khi đó $L/K$ chuẩn tắc nhưng không tách được. Nhóm của nó là tầm thường, và $L^G = L \neq K$.
:::

Hai ví dụ cuối thất bại theo những cách khác nhau: ví dụ thứ nhất thiếu nghiệm, và ví dụ thứ hai có quá ít nghiệm phân biệt. Định lý nói rằng đây là hai cách thất bại duy nhất.

Các mở rộng Galois hành xử tốt khi đi lên từ trường cơ sở, nhưng không tốt khi đi xuống.

::: proposition prop:ftgt-galois-over-intermediate (Galois trên một trường trung gian)
Cho $L/K$ là Galois và $E$ là một trường trung gian. Khi đó $L/E$ là Galois, và $\operatorname{Gal}(L/E)$ là một nhóm con của $\operatorname{Gal}(L/K)$ có cấp $[L : E]$.
:::

::: proof
Theo (a), $L$ là trường phân rã trên $K$ của một đa thức tách được $f \in K[x]$. Khi đó $L$ cũng được sinh trên $E$ bởi các nghiệm của $f$, nên nó là trường phân rã của $f$ trên $E$. Vậy $L/E$ là Galois theo (a), và $\lvert\operatorname{Gal}(L/E)\rvert = [L : E]$ theo (c). Một tự đẳng cấu giữ cố định $E$ thì giữ cố định $K$, nên $\operatorname{Gal}(L/E) \subseteq \operatorname{Gal}(L/K)$.
:::

::: lean prop:ftgt-galois-over-intermediate
:::

Bản thân trường $E$ không nhất thiết Galois trên $K$: $\mathbb{Q}(\sqrt[3]{2})$ nằm trong mở rộng Galois $\mathbb{Q}(\sqrt[3]{2}, \omega)$ của $\mathbb{Q}$. Những trường trung gian nào là Galois trên $K$ là phần 3 của định lý cơ bản.

::: pitfall pit:ftgt-not-transitive (Tính Galois không có tính bắc cầu)
Nếu $L/E$ và $E/K$ là Galois thì $L/K$ không nhất thiết là Galois. Trong $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt[4]{2})$, cả hai bước có bậc 2 nên là Galois, nhưng $\mathbb{Q}(\sqrt[4]{2})/\mathbb{Q}$ không chuẩn tắc (@ex:sepn-not-transitive). Nó chỉ có hai tự đẳng cấu, $\sqrt[4]{2} \mapsto \pm\sqrt[4]{2}$, và bậc của nó là 4.
:::

Mọi mở rộng hữu hạn tách được $L/K$ nằm trong một mở rộng Galois. Bao đóng chuẩn tắc $M$ của nó (@def:sepn-normal-closure) là trường phân rã của tích các đa thức tối tiểu phân biệt của các phần tử sinh, một đa thức tách được. Vậy $M/K$ là Galois theo (a). Đây là cách các câu hỏi về một trường như $\mathbb{Q}(\sqrt[3]{2})$ được trả lời: ta chuyển sang $\mathbb{Q}(\sqrt[3]{2}, \omega)$ và dùng nhóm của nó.

::: check chk:ftgt-galois
1. $\mathbb{Q}(\sqrt 2, i)/\mathbb{Q}$ có là Galois không? Hãy cho một đa thức mà nó là trường phân rã.
2. Dùng điều kiện (d) và tự đẳng cấu $\sigma \colon \sqrt 2 \mapsto -\sqrt 2$, $\sqrt 3 \mapsto \sqrt 3$ để chỉ ra rằng $\sqrt 2 + \sqrt 3 + \sqrt 6$ không là số hữu tỉ.
3. Tìm đa thức tối tiểu của $\omega\theta$ trên $\mathbb{Q}$ từ quỹ đạo của nó dưới $S_3$, trong đó $\theta = \sqrt[3]{2}$.
:::
