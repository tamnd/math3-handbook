---
title: "Các mô hình nguyên tố"
source: content/F8-model-theory/08-omitting-types/04-omty-prime.md
source_hash: "d5fa77d3"
translator: agent
reviewed_by: ""
---

Mô hình chuẩn của số học có một phép nhúng sơ cấp vào mỗi mô hình của số học đúng. Mục này hỏi những lý thuyết đầy đủ nào có một mô hình nhỏ nhất như vậy. Câu trả lời dùng cả hai nửa của định lý bỏ qua kiểu. Một mô hình nhỏ nhất chỉ thực hiện các kiểu cô lập, và một mô hình đếm được có tính chất này là mô hình nhỏ nhất.

## Mô hình nguyên tố và mô hình nguyên tử

::: definition def:omty-prime (Mô hình nguyên tố, mô hình nguyên tử)
Cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ và cho $\mathfrak{M} \models T$.

1. Cấu trúc $\mathfrak{M}$ là một **mô hình nguyên tố** của $T$ nếu $\mathfrak{M}$ có một phép nhúng sơ cấp vào mỗi mô hình của $T$.
2. Cấu trúc $\mathfrak{M}$ là một **mô hình nguyên tử** của $T$ nếu với mỗi $n \geq 1$ và mỗi $a \in M^n$, kiểu $\operatorname{tp}^{\mathfrak{M}}(a) \in S_n(T)$ là cô lập.
:::

Từ “nguyên tử” bắt nguồn từ đại số Boole, và không có liên hệ gì với các công thức nguyên tử. Nếu $\theta(x)$ cô lập $\operatorname{tp}(a)$, thì $\theta \in \operatorname{tp}(a)$, như Mục 8.2 đã chỉ ra. Theo Mục 8.1, $\mathfrak{N}$ là một mô hình nguyên tố của số học đúng, và mô hình này là nguyên tử, vì $x = \bar{n}$ cô lập kiểu của $n$.

Các chứng minh dưới đây mở rộng các ánh xạ sơ cấp bộ phận (@def:mstr-partial-elementary) mỗi lần một phần tử. Bước sau là cốt lõi của tất cả các chứng minh ấy. Ta cho phép $n = 0$, và khi đó cả hai kiểu của bộ rỗng đều là $T$. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình của một lý thuyết đầy đủ $T$, cho $a \in M^n$ và $a' \in N^n$ thỏa mãn $\operatorname{tp}(a) = \operatorname{tp}(a')$, và cho $b \in M$. Giả sử $\theta(x, y)$ cô lập $\operatorname{tp}(a, b)$. Khi đó $\exists y \, \theta(a, y)$ đúng trong $\mathfrak{M}$, nên $\exists y \, \theta(x, y) \in \operatorname{tp}(a) = \operatorname{tp}(a')$, và có một $b' \in N$ thỏa mãn $\mathfrak{N} \models \theta(a', b')$. Vì $\theta$ kéo theo mỗi công thức của $\operatorname{tp}(a, b)$ modulo $T$, bộ $(a', b')$ thực hiện kiểu này, và do đó $\operatorname{tp}(a', b') = \operatorname{tp}(a, b)$. Ta gọi đây là *bước tiến*.

::: theorem thm:omty-prime-atomic (Nguyên tố nghĩa là đếm được và nguyên tử)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ.

1. Mỗi mô hình nguyên tố của $T$ là đếm được và nguyên tử.
2. Mỗi mô hình nguyên tử đếm được của $T$ là nguyên tố.
3. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình nguyên tử đếm được của $T$. Khi đó mỗi ánh xạ sơ cấp bộ phận từ một tập con hữu hạn của $M$ vào $N$ mở rộng được thành một đẳng cấu. Nói riêng, $\mathfrak{M} \cong \mathfrak{N}$, và hai mô hình nguyên tố bất kỳ của $T$ đẳng cấu với nhau.
:::

::: proof
1. Cho $\mathfrak{M}$ là một mô hình nguyên tố. Lý thuyết $T$ có một mô hình đếm được $\mathfrak{K}_0$: một mô hình hữu hạn, hoặc một cấu trúc con sơ cấp đếm được của một mô hình vô hạn, theo @thm:mstr-downward. Khi đó $\mathfrak{M}$ có một phép nhúng sơ cấp vào $\mathfrak{K}_0$, nên $\mathfrak{M}$ đếm được. Cho $a \in M^n$, và giả sử $p = \operatorname{tp}(a)$ không cô lập. Theo @thm:omty-omitting-types, có một mô hình $\mathfrak{K}$ của $T$ bỏ qua $p$. Một phép nhúng sơ cấp $h \colon \mathfrak{M} \to \mathfrak{K}$ biến $a$ thành một bộ $h(a)$ thực hiện $p$. Đây là một mâu thuẫn, nên $\mathfrak{M}$ là nguyên tử.

2. Cho $\mathfrak{M}$ là một mô hình đếm được và nguyên tử, liệt kê $M$ thành $m_0, m_1, m_2, \dots$, và cho $\mathfrak{N} \models T$. Gọi $f_0$ là ánh xạ rỗng. Ánh xạ này là sơ cấp bộ phận, vì $\mathfrak{M} \equiv \mathfrak{N}$ do $T$ đầy đủ. Cho một ánh xạ sơ cấp bộ phận $f_k$ có miền xác định $\{m_0, \dots, m_{k-1}\}$; khi đó kiểu của $(m_0, \dots, m_k)$ là cô lập. Bước tiến cho ta $b' \in N$ sao cho $f_{k+1} = f_k \cup \{(m_k, b')\}$ là sơ cấp bộ phận. Hợp của các ánh xạ $f_k$ là một ánh xạ sơ cấp bộ phận có miền xác định $M$, tức là một phép nhúng sơ cấp. Nếu $M$ hữu hạn, thì danh sách dừng lại, và ánh xạ cuối cùng là phép nhúng cần tìm.

3. Cho $f_0$ là một ánh xạ sơ cấp bộ phận từ một tập con hữu hạn của $M$ vào $N$, và liệt kê $M$ và $N$ như trên. Ở bước $2k$, ta mở rộng ánh xạ tới phần tử đầu tiên của $M$ chưa thuộc miền xác định, bằng bước tiến trong $\mathfrak{M}$. Ở bước $2k+1$, ta mở rộng ánh xạ tới phần tử đầu tiên của $N$ chưa thuộc tập giá trị, bằng bước tiến cho ánh xạ ngược, trong đó ta dùng giả thiết $\mathfrak{N}$ là nguyên tử. Hợp của các ánh xạ này là sơ cấp bộ phận, có miền xác định $M$ và tập giá trị $N$. Vậy hợp ấy là một đẳng cấu. Để có câu cuối cùng, ta dùng phần 1 và ánh xạ rỗng.
:::

## Khi nào có một mô hình nguyên tố

::: theorem thm:omty-prime-exists (Sự tồn tại của mô hình nguyên tố)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ. Khi đó $T$ có một mô hình nguyên tố khi và chỉ khi với mỗi $n \geq 1$, các kiểu cô lập trù mật trong $S_n(T)$, tức là mỗi tập cơ sở $[\varphi]$ khác rỗng chứa một kiểu cô lập.
:::

::: proof
Cho $\mathfrak{M}$ là một mô hình nguyên tố và cho $[\varphi] \neq \emptyset$. Khi đó $T \cup \{\exists x \, \varphi\}$ có một mô hình, nên $\exists x \, \varphi \in T$, và $\mathfrak{M} \models \varphi(a)$ với một $a$ nào đó. Theo phần 1 của @thm:omty-prime-atomic, $\operatorname{tp}(a)$ là cô lập, và kiểu này thuộc $[\varphi]$.

Ngược lại, giả sử các kiểu cô lập là trù mật. Với mỗi $n$, gọi $\Sigma_n(x_1, \dots, x_n)$ là tập các công thức $\neg \theta$, trong đó $\theta$ cô lập một kiểu nào đó trong $S_n(T)$. Một bộ $a$ của một mô hình của $T$ thực hiện $\Sigma_n$ khi và chỉ khi $\operatorname{tp}(a)$ không cô lập. Thật vậy, nếu $\theta$ cô lập $\operatorname{tp}(a)$, thì $\theta \in \operatorname{tp}(a)$, và $a$ không thỏa mãn $\neg \theta$. Nếu $a$ thỏa mãn một $\theta$ nào đó cô lập một kiểu $p$, thì $a$ thực hiện $p$, và $\operatorname{tp}(a) = p$, vì cả hai kiểu đều đầy đủ.

Giả sử $\Sigma_n$ là một kiểu bộ phận và $\varphi$ cô lập kiểu này trên $T$. Khi đó $[\varphi] \neq \emptyset$, nên tập này chứa một kiểu $p$ mà một $\theta$ nào đó cô lập. Mỗi mô hình của $T$ thực hiện $p$ theo @prop:omty-isolated-realized, và một bộ thực hiện $p$ thỏa mãn $\varphi \wedge \theta$. Nhưng $T \models \forall x \, (\varphi \to \neg \theta)$, vì $\neg \theta \in \Sigma_n$. Đây là một mâu thuẫn. Vậy mỗi $\Sigma_n$ là kiểu bộ phận thì không cô lập. Theo @thm:omty-omitting-types, $T$ có một mô hình đếm được $\mathfrak{M}$ bỏ qua các $\Sigma_n$ này, còn các $\Sigma_n$ khác thì bị mỗi mô hình bỏ qua. Khi đó mỗi bộ của $\mathfrak{M}$ có kiểu cô lập, nên $\mathfrak{M}$ là nguyên tử, và $\mathfrak{M}$ là nguyên tố theo phần 2 của @thm:omty-prime-atomic.
:::

Khi các kiểu cô lập không trù mật, không gian kiểu là lớn. Bổ đề sau đếm các nhánh của một cây công thức, và Mục 8.8 dùng lại bổ đề này.

::: lemma lem:omty-binary-tree (Một cây công thức nhị phân)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được, cho $T$ là một tập $\mathcal{L}$-câu có mô hình, và cho $n \geq 1$. Giả sử với mỗi dãy hữu hạn $s$ gồm các số không và số một có một công thức $\varphi_s(x)$ sao cho:

1. tập $T \cup \{\exists x \, \varphi_s\}$ có một mô hình;
2. ta có $T \models \forall x \, (\varphi_{s0} \to \varphi_s)$ và $T \models \forall x \, (\varphi_{s1} \to \varphi_s)$;
3. ta có $T \models \neg \exists x \, (\varphi_{s0} \wedge \varphi_{s1})$.

Khi đó $|S_n(T)| = 2^{\aleph_0}$.
:::

::: proof
Với một dãy vô hạn $g = (g_0, g_1, \dots)$ gồm các số không và số một, đặt $g|k = (g_0, \dots, g_{k-1})$. Một phần hữu hạn của $\{\varphi_{g|k} : k \in \mathbb{N}\}$ được suy ra từ $\varphi_{g|k}$ với $k$ lớn nhất có trong phần ấy, theo điều kiện 2. Vậy phần ấy có một nghiệm trong một mô hình của $T$, theo điều kiện 1. Theo tính compact, một mô hình nào đó của $T$ thực hiện toàn bộ tập này, và kiểu $p_g \in S_n(T)$ của một bộ thực hiện tập này chứa mỗi $\varphi_{g|k}$. Cho $g \neq h$, và gọi $k$ là vị trí đầu tiên mà hai dãy khác nhau, chẳng hạn $g_k = 0$ và $h_k = 1$. Với $s = g|k = h|k$, kiểu $p_g$ chứa $\varphi_{s0}$ và $p_h$ chứa $\varphi_{s1}$. Theo điều kiện 3, hai công thức này không có nghiệm chung, nên $p_g \neq p_h$. Ta được $2^{\aleph_0}$ kiểu khác nhau. Ngược lại, $\mathcal{L}$ có đếm được công thức, và một kiểu là một tập công thức, nên $|S_n(T)| \leq 2^{\aleph_0}$.
:::

@fig:omty-tree cho thấy cây này.

::: figure fig:omty-tree {fig=f8-omty-tree width=0.8}
Một cây công thức nhị phân. Mỗi nút $\varphi_s$ có hai nút con; mỗi nút con kéo theo $\varphi_s$, và hai nút con mâu thuẫn với nhau. Mỗi nhánh vô hạn cho một kiểu $p_g$, và hai nhánh tách nhau tại một nút cho hai kiểu khác nhau. Hình vẽ cho thấy bốn mức.
:::

::: corollary cor:omty-no-prime-many (Không có mô hình nguyên tố thì có nhiều kiểu)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ không có mô hình nguyên tố. Khi đó $|S_n(T)| = 2^{\aleph_0}$ với một $n$ nào đó.
:::

::: proof
Theo @thm:omty-prime-exists, có một tập cơ sở $[\varphi]$ khác rỗng của một $S_n(T)$ nào đó không chứa kiểu cô lập nào. Đặt $\varphi_{\emptyset} = \varphi$. Cho $\varphi_s$ thỏa mãn $[\varphi_s] \neq \emptyset$ và không có kiểu cô lập nào trong $[\varphi_s]$; khi đó tập $[\varphi_s]$ không chỉ gồm một điểm, theo @prop:omty-isolated-point. Lấy hai kiểu $p \neq q$ trong tập này và một công thức $\psi \in p \setminus q$, rồi đặt $\varphi_{s0} = \varphi_s \wedge \psi$ và $\varphi_{s1} = \varphi_s \wedge \neg \psi$. Các tập $[\varphi_{s0}] \ni p$ và $[\varphi_{s1}] \ni q$ khác rỗng, và không chứa kiểu cô lập nào. Các điều kiện của @lem:omty-binary-tree được thỏa mãn.
:::

Vậy một lý thuyết đầy đủ trong một ngôn ngữ đếm được có đếm được $n$-kiểu với mỗi $n$ thì có một mô hình nguyên tố.

## Các ví dụ

::: example ex:omty-prime-fields (Các mô hình nguyên tố của các trường)
*Trường đóng đại số.* Gọi $\overline{\mathbb{Q}}$ là trường các số phức đại số trên $\mathbb{Q}$. Trường này là một mô hình của $\operatorname{ACF}_0$, một lý thuyết đầy đủ theo @cor:acfm-complete. Cho $K \models \operatorname{ACF}_0$. Trường nguyên tố của $K$ là một bản sao của $\mathbb{Q}$. Vì $\overline{\mathbb{Q}}$ là đại số trên $\mathbb{Q}$, phần 1 của @thm:aclo-uniqueness mở rộng phép nhúng của $\mathbb{Q}$ vào $K$ thành một phép nhúng của $\overline{\mathbb{Q}}$ vào $K$. Một phép bao hàm giữa các trường đóng đại số là sơ cấp, theo phần 2 của @cor:acfm-complete. Vậy $\overline{\mathbb{Q}}$ là mô hình nguyên tố của $\operatorname{ACF}_0$.

*Trường đóng thực.* Gọi $\mathbb{R}_{\mathrm{alg}}$ là trường sắp thứ tự gồm các số thực đại số trên $\mathbb{Q}$. Trường này là một bao đóng thực của $\mathbb{Q}$ theo @cor:rcfm-algebraic-part, và $\operatorname{RCF}$ là đầy đủ theo @cor:rcfm-decidable. Cho $K \models \operatorname{RCF}$. Trường $K$ chứa $\mathbb{Q}$ cùng với thứ tự của $\mathbb{Q}$, và các phần tử của $K$ đại số trên $\mathbb{Q}$ tạo thành một bao đóng thực của $\mathbb{Q}$, cũng theo hệ quả ấy. Các bao đóng thực là duy nhất sai khác một đẳng cấu bảo toàn thứ tự (@thm:rcfm-real-closure). Vậy $\mathbb{R}_{\mathrm{alg}}$ có một phép nhúng vào $K$, và phép nhúng này là sơ cấp, vì một phép bao hàm giữa các trường đóng thực là sơ cấp (@cor:rcfm-decidable). Vậy $\mathbb{R}_{\mathrm{alg}}$ là mô hình nguyên tố của $\operatorname{RCF}$.
:::

@fig:omty-prime cho thấy trường hợp thứ nhất.

::: figure fig:omty-prime {fig=f8-omty-prime width=0.8}
Mô hình nguyên tố $\overline{\mathbb{Q}}$ của $\operatorname{ACF}_0$ bên trong ba mô hình khác: bao đóng đại số của $\mathbb{Q}(t)$, trường $\mathbb{C}$, và bao đóng đại số của một trường có hai phần tử siêu việt độc lập. Mỗi mũi tên là một phép nhúng sơ cấp.
:::

Phép nhúng của một mô hình nguyên tố không nhất thiết là duy nhất. Phép liên hợp phức ánh xạ $\overline{\mathbb{Q}}$ lên chính trường này và không phải là ánh xạ đồng nhất trên đó, nên cho ta một phép nhúng thứ hai của $\overline{\mathbb{Q}}$ vào $\mathbb{C}$.

::: example ex:omty-independent (Các vị từ độc lập)
Cho $\mathcal{L} = \{P_0, P_1, P_2, \dots\}$ gồm các ký hiệu quan hệ một ngôi. Với các tập hữu hạn rời nhau $I, J \subseteq \mathbb{N}$, gọi $\gamma_{I, J}(x)$ là $\bigwedge_{i \in I} P_i(x) \wedge \bigwedge_{j \in J} \neg P_j(x)$. Cho $T$ nói rằng, với mọi $I, J$ như vậy và với mỗi $k \geq 1$, có ít nhất $k$ phần tử thỏa mãn $\gamma_{I, J}$.

*Lý thuyết $T$ là đầy đủ.* Cố định $m$, và gọi $T_m$ là tập các tiên đề của $T$ với $I \cup J \subseteq \{0, \dots, m-1\}$. Một mô hình đếm được của $T_m$ trong ngôn ngữ $\{P_0, \dots, P_{m-1}\}$ được chia thành $2^m$ tập mà các $\gamma_{I, J}$ với $I \cup J = \{0, \dots, m-1\}$ định nghĩa, và mỗi tập ấy là vô hạn đếm được. Hai mô hình như vậy đẳng cấu với nhau qua một ánh xạ ghép các phần này với nhau. Vậy $T_m$ là $\aleph_0$-phạm trù và không có mô hình hữu hạn nào, nên $T_m$ là đầy đủ theo tiêu chuẩn Vaught (@thm:mstr-vaught). Một câu của $\mathcal{L}$ chỉ nhắc đến $P_0, \dots, P_{m-1}$ với một $m$ nào đó, nên $T_m \subseteq T$ quyết định câu ấy.

*Không $1$-kiểu nào là cô lập.* Cho $\varphi(x)$ là một công thức có một nghiệm $b$ trong một mô hình đếm được $\mathfrak{M}$ của $T$, và cho $P_0, \dots, P_{m-1}$ chứa các ký hiệu của $\varphi$. Gọi $D$ là phần của $M$ chứa $b$ mà một $\gamma_{I, J}$ với $I \cup J = \{0, \dots, m-1\}$ định nghĩa. Phần này vô hạn, và chứa cả những phần tử trong $P_m$ lẫn những phần tử ngoài $P_m$. Một song ánh của $M$ ánh xạ mỗi phần như vậy lên chính phần ấy là một tự đẳng cấu của thu hẹp về $\{P_0, \dots, P_{m-1}\}$, nên bảo toàn $\varphi$. Một trong các song ánh này biến $b$ thành một phần tử $b'$ thỏa mãn $P_m(b) \leftrightarrow \neg P_m(b')$. Vậy modulo $T$, công thức $\varphi$ không kéo theo $P_m(x)$ và cũng không kéo theo $\neg P_m(x)$, và $\varphi$ không cô lập kiểu nào trong $S_1(T)$.

Vậy $[x = x]$ không chứa kiểu cô lập nào, và $T$ không có mô hình nguyên tố theo @thm:omty-prime-exists. Quả thật, $S_1(T)$ có $2^{\aleph_0}$ điểm, mỗi tập $X \subseteq \mathbb{N}$ gồm các chỉ số $i$ có $P_i(x)$ cho một điểm.
:::

::: check chk:omty-prime

1. Chỉ ra rằng $(\mathbb{Q}, <)$ là một mô hình nguyên tố của lý thuyết các thứ tự trù mật không có điểm đầu mút.
2. Trường $\mathbb{R}$ có phải là một mô hình nguyên tố của $\operatorname{RCF}$ không? Trường $\mathbb{C}$ có phải là một mô hình nguyên tố của $\operatorname{ACF}_0$ không?
3. Trong @ex:omty-independent, vì sao lý thuyết ấy vẫn có một mô hình đếm được, mặc dù không có mô hình nguyên tố?
:::
