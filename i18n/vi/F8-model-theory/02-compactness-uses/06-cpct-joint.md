---
title: "Hai lý thuyết cùng một lúc"
source: content/F8-model-theory/02-compactness-uses/06-cpct-joint.md
source_hash: "c2355e19"
translator: agent
reviewed_by: ""
---

Một cấu trúc $\mathfrak{A}$ có hai mở rộng sơ cấp, và mỗi mở rộng thêm vào một thứ mà ta muốn có. Liệu một mở rộng sơ cấp có thể chứa cả hai không? Và nếu hai lý thuyết trong hai ngôn ngữ khác nhau đều có mô hình, thì khi nào chúng có một mô hình chung?

## Phép hợp nhất sơ cấp

::: theorem thm:cpct-amalgamation (Phép hợp nhất sơ cấp)
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các $\mathcal{L}$-cấu trúc và $A$ là một tập con chung của $M$ và $N$, sao cho
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N} \models \varphi(a) $$
với mỗi $\mathcal{L}$-công thức $\varphi(x)$ và mỗi bộ hữu hạn $a$ trong $A$. Khi đó có một mở rộng sơ cấp $\mathfrak{K}$ của $\mathfrak{N}$ và một phép nhúng sơ cấp $g \colon \mathfrak{M} \to \mathfrak{K}$ sao cho $g(a) = a$ với mọi $a \in A$. Nói riêng, điều này đúng nếu $A$ là miền của một cấu trúc con sơ cấp chung của $\mathfrak{M}$ và $\mathfrak{N}$.
:::

::: proof
Giả thiết nói rằng phép bao hàm của $A$ vào $N$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$ (@def:mstr-partial-elementary). Vậy @thm:mstr-extend-map cho $\mathfrak{K}$ và $g$. Bốn bước của phương pháp nằm trong chứng minh của định lý đó. Nếu $\mathfrak{A} \preccurlyeq \mathfrak{M}$ và $\mathfrak{A} \preccurlyeq \mathfrak{N}$, thì cả hai vế của sự tương đương đều nói $\mathfrak{A} \models \varphi(a)$.
:::

::: lean thm:cpct-amalgamation
:::

@fig:cpct-amalgam cho thấy dạng mà ta dùng nhiều nhất của định lý. Nếu ta được cho các phép nhúng của $\mathfrak{A}$ thay cho các phép bao hàm, ta đổi tên các phần tử.

::: figure fig:cpct-amalgam {fig=f8-cpct-amalgam width=0.6}
Hình vuông ứng với một cấu trúc con sơ cấp chung $\mathfrak{A}$. Cả bốn mũi tên là các phép nhúng sơ cấp, và hai con đường từ $\mathfrak{A}$ tới $\mathfrak{K}$ là cùng một ánh xạ. Hình vẽ không nói những phần tử nào của $\mathfrak{M}$ và $\mathfrak{N}$ nằm ngoài $\mathfrak{A}$ có cùng ảnh.
:::

::: example ex:cpct-amalgams (Một khe, ba cấu trúc hợp nhất)
Cho $\mathfrak{A} = (\mathbb{Q}, <)$. Cho $\mathfrak{M}$ là thứ tự trên $\mathbb{Q} \cup \{s\}$ và $\mathfrak{N}$ là thứ tự trên $\mathbb{Q} \cup \{t\}$, trong đó cả $s$ và $t$ đều lớn hơn các số hữu tỉ $q$ có $q \leq 0$ hoặc $q^2 < 2$, và nhỏ hơn mọi số hữu tỉ khác. Cả ba đều là mô hình của $\operatorname{DLO}$, và theo @thm:dfn-dlo-qe, $\mathfrak{M}$ và $\mathfrak{N}$ là các mở rộng sơ cấp của $\mathfrak{A}$. Trong một cấu trúc hợp nhất $\mathfrak{K}$, ta có thể có $g(s) = t$. Nhưng $g(s) < t$ và $t < g(s)$ cũng có thể xảy ra, chẳng hạn trong $\mathbb{Q} \cup \{s\} \cup \{t\}$ với các điểm được thêm vào giữa $s$ và $t$. Vậy $\mathfrak{K}$ không phải là duy nhất.
:::

## Hai ngôn ngữ

Bây giờ cho $\mathcal{L}_1$ và $\mathcal{L}_2$ là hai ngôn ngữ với phần chung $\mathcal{L}_0 = \mathcal{L}_1 \cap \mathcal{L}_2$. Một phép nhúng giữa một $\mathcal{L}_1$-cấu trúc và một $\mathcal{L}_2$-cấu trúc chỉ có thể tương thích với các ký hiệu chung. Ta nói rằng một ánh xạ là *$\mathcal{L}_0$-sơ cấp* nếu nó là sơ cấp giữa các thu hẹp về $\mathcal{L}_0$.

::: lemma lem:cpct-two-languages (Một bước giữa hai ngôn ngữ)
Cho $\mathfrak{M}$ là một $\mathcal{L}_1$-cấu trúc và $\mathfrak{N}$ là một $\mathcal{L}_2$-cấu trúc. Cho $A \subseteq M$, và cho $f \colon A \to N$ là một ánh xạ sơ cấp bộ phận giữa các thu hẹp về $\mathcal{L}_0$. Khi đó có một mở rộng sơ cấp $\mathfrak{N}'$ của $\mathfrak{N}$, trong ngôn ngữ $\mathcal{L}_2$, và một ánh xạ $\mathcal{L}_0$-sơ cấp $g \colon M \to N'$ mở rộng ánh xạ $f$.
:::

::: proof
Ta lặp lại chứng minh của @thm:mstr-extend-map và để ý đến các ngôn ngữ.

*Bước 1.* Lấy các hằng $c_b$ cho $b \in N$. Với $m \in M \setminus A$, lấy một hằng mới $d_m$, và với $m \in A$, cho $d_m$ là $c_{f(m)}$.

*Bước 2.* Cho $\Sigma$ chứa sơ đồ sơ cấp của $\mathfrak{N}$ trong $\mathcal{L}_2$, và mọi câu $\varphi(d_m)$ với một $\mathcal{L}_0$-công thức $\varphi(x)$ và một bộ $m$ trong $M$ có $\mathfrak{M} \models \varphi(m)$.

*Bước 3.* Trong một phần hữu hạn, các câu thuộc loại thứ hai có hội là $\psi(d_a, d_e)$, với một $\mathcal{L}_0$-công thức $\psi$. Ở đây $a$ nằm trong $A$, và các thành phần của $e$ là những phần tử khác nhau ở ngoài $A$.

*Bước 4.* Ta có $\mathfrak{M} \models \exists y \, \psi(a, y)$. Đây là một công thức của $\mathcal{L}_0$, nên $\mathfrak{N} \models \exists y \, \psi(f(a), y)$. Một nhân chứng trong $N$ cho giá trị của các hằng $d_e$, và $\mathfrak{N}_N$ với các giá trị này thỏa mãn phần hữu hạn.

Theo tính compact, tập $\Sigma$ có một mô hình. Ta có thể lấy thu hẹp của mô hình ấy về $\mathcal{L}_2$ là một mở rộng sơ cấp $\mathfrak{N}'$ của $\mathfrak{N}$, và $g(m)$ là giá trị của $d_m$. Vì $\Sigma$ chứa $\varphi(d_m)$ hoặc $\neg \varphi(d_m)$ với mỗi $\mathcal{L}_0$-công thức, ánh xạ $g$ là $\mathcal{L}_0$-sơ cấp.
:::

::: lean lem:cpct-two-languages
:::

::: theorem thm:cpct-robinson (Định lý Robinson về tính phi mâu thuẫn chung)
Cho $T_1$ là một $\mathcal{L}_1$-lý thuyết và $T_2$ là một $\mathcal{L}_2$-lý thuyết, mỗi lý thuyết đều có một mô hình. Cho $T_0$ là một lý thuyết đầy đủ trong $\mathcal{L}_0 = \mathcal{L}_1 \cap \mathcal{L}_2$ với $T_1 \models T_0$ và $T_2 \models T_0$. Khi đó $T_1 \cup T_2$ có một mô hình.
:::

::: proof
Cho $\mathfrak{M}_0$ là một mô hình của $T_1$ và $\mathfrak{N}_0$ là một mô hình của $T_2$. Các thu hẹp của chúng về $\mathcal{L}_0$ là các mô hình của lý thuyết đầy đủ $T_0$. Vậy hai thu hẹp này thỏa mãn cùng các câu, và ánh xạ rỗng giữa chúng là một ánh xạ sơ cấp bộ phận. Ta dùng @lem:cpct-two-languages theo cả hai chiều, luân phiên nhau.

Bổ đề cho một mở rộng $\mathcal{L}_2$-sơ cấp $\mathfrak{N}_1 \succcurlyeq \mathfrak{N}_0$ và một ánh xạ $\mathcal{L}_0$-sơ cấp $g_0 \colon M_0 \to N_1$. Ánh xạ ngược của $g_0$ là một ánh xạ sơ cấp bộ phận đối với $\mathcal{L}_0$, từ tập con $g_0(M_0)$ của $N_1$ tới $M_0$. Vậy có một mở rộng $\mathcal{L}_1$-sơ cấp $\mathfrak{M}_1 \succcurlyeq \mathfrak{M}_0$ và một ánh xạ $\mathcal{L}_0$-sơ cấp $h_0 \colon N_1 \to M_1$ sao cho $h_0(g_0(m)) = m$ với mỗi $m \in M_0$. Sau đó ta mở rộng ánh xạ ngược của $h_0$ thành một ánh xạ $g_1 \colon M_1 \to N_2$, và cứ tiếp tục như vậy:
$$ M_0 \xrightarrow{g_0} N_1 \xrightarrow{h_0} M_1 \xrightarrow{g_1} N_2 \xrightarrow{h_1} M_2 \to \cdots , \qquad h_i(g_i(m)) = m , \quad g_{i + 1}(h_i(n)) = n . $$

Các $\mathfrak{M}_i$ tạo thành một xích sơ cấp trong ngôn ngữ $\mathcal{L}_1$, và các $\mathfrak{N}_i$ tạo thành một xích sơ cấp trong $\mathcal{L}_2$. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các hợp. Theo @thm:mstr-elementary-chain, $\mathfrak{M}$ là một mô hình của $T_1$ và $\mathfrak{N}$ là một mô hình của $T_2$. Với $m \in M_i$ ta có $g_{i + 1}(m) = g_{i + 1}(h_i(g_i(m))) = g_i(m)$. Vậy các $g_i$ ghép lại thành một ánh xạ $g \colon M \to N$. Ánh xạ này là toàn ánh, vì mỗi $n \in N_{i + 1}$ là giá trị của $g_{i + 1}$ tại $h_i(n)$. Mỗi $g_i$ là đơn ánh và tương thích với các ký hiệu của $\mathcal{L}_0$. Vậy $g$ là một đẳng cấu giữa các thu hẹp về $\mathcal{L}_0$.

Bây giờ với mỗi ký hiệu của $\mathcal{L}_2$ không thuộc $\mathcal{L}_1$, ta cho nó trên $M$ ý nghĩa mà nó có trên $N$, chuyển về bằng $g^{-1}$. Kết quả là một cấu trúc cho $\mathcal{L}_1 \cup \mathcal{L}_2$. Thu hẹp của nó về $\mathcal{L}_1$ là $\mathfrak{M}$, và thu hẹp của nó về $\mathcal{L}_2$ đẳng cấu với $\mathfrak{N}$ qua $g$. Vậy đó là một mô hình của $T_1 \cup T_2$.
:::

::: lean thm:cpct-robinson
:::

Từng ánh xạ $g_i$ riêng lẻ không nhất thiết là toàn ánh. Chỉ nhờ việc tiến lùi giữa hai xích mà hợp của các $g_i$ là toàn ánh.

::: example ex:cpct-not-complete (Lý thuyết chung phải đầy đủ)
Cho $T_1$ nói trong ngôn ngữ $\{P\}$ rằng $P$ có đúng một phần tử và có đúng một phần tử nằm ngoài $P$. Cho $T_2$ nói trong ngôn ngữ $\{Q\}$ rằng $Q$ có đúng một phần tử và có đúng hai phần tử nằm ngoài $Q$. Ngôn ngữ chung chỉ có dấu bằng. Cả hai lý thuyết đều có mô hình, và $T_0 = \emptyset$ suy ra từ cả hai. Nhưng một mô hình của cả hai sẽ vừa có hai phần tử vừa có ba phần tử. Lý thuyết $T_0$ không đầy đủ: nó không quyết định số phần tử.
:::

::: check chk:cpct-joint

1. Trong chứng minh của @thm:cpct-robinson, ta có $\mathfrak{N}_0 \preccurlyeq \mathfrak{N}_1$ trong ngôn ngữ nào? Vì sao $\mathcal{L}_0$ là không đủ?
2. Cho $\mathcal{L}_1 = \mathcal{L}_2$. Khi đó @thm:cpct-robinson nói gì?
3. Cho $T_1$ và $T_2$ là các lý thuyết có mô hình vô hạn trong các ngôn ngữ $\{P\}$ và $\{Q\}$, với hai ký hiệu khác nhau $P$ và $Q$. Chúng có một mô hình chung không?
:::
