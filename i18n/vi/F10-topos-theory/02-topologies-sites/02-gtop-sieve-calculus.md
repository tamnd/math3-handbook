---
title: "Nhắc lại về sàng"
source: content/F10-topos-theory/02-topologies-sites/02-gtop-sieve-calculus.md
source_hash: "927bdae5"
translator: agent
reviewed_by: ""
---

Chương 1 định nghĩa một sàng (sieve) trên một vật $c$ là một tập các mũi tên đi vào $c$ đóng với phép hợp thành bên phải (@def:pshf-sieve). Chương ấy cũng định nghĩa kéo lùi $f^* S = \{ g : fg \in S \}$. Mục này thêm sàng mà một họ các mũi tên sinh ra, tập hợp các quy tắc cho kéo lùi, và chỉ ra cách một tiền bó gặp một sàng. Trong cả chương, $\mathcal{C}$ là một phạm trù nhỏ, và $fg$ là hợp thành trong đó $g$ đi trước. Ta viết $\top_c$ cho sàng cực đại trên $c$ và $\varnothing$ cho sàng rỗng. Với một sàng $S$ trên $c$ và một vật $d$, $S(d)$ là tập các mũi tên $d \to c$ nằm trong $S$.

## Sàng của một họ

Ta làm với các mũi tên điều mà Mục 2.1 đã làm với các tập mở.

::: definition def:gtop-generated-sieve (Sàng sinh bởi một họ) {lean="none: Mathlib có sàng sinh bởi một họ dưới tên CategoryTheory.Sieve.generate, và chương này không có liên kết với Lean"}
Cho $F = (f_i \colon c_i \to c)_{i \in I}$ là một họ các mũi tên đi vào $c$. *Sàng sinh bởi* $F$ là
$$ \langle F \rangle = \{ f_i u : i \in I, \ u \text{ là một mũi tên có đích } c_i \} . $$
Với hữu hạn mũi tên, ta viết $\langle f_1, \dots, f_n \rangle$.
:::

Vậy một mũi tên $g$ đi vào $c$ nằm trong $\langle F \rangle$ khi và chỉ khi nó phân tích được qua một $f_i$ nào đó. Sàng này không chứa các mũi tên không phân tích được qua thành viên nào của họ. Họ rỗng sinh ra sàng rỗng. Một họ chứa $1_c$, hoặc chứa một toàn cấu chẻ bất kỳ lên $c$, sinh ra $\top_c$.

::: example ex:gtop-generated (Các sàng sinh bởi một họ)
1. Trong một tập sắp thứ tự bộ phận, một sàng trên $p$ là một tập dưới nằm trong $\mathord{\downarrow} p = \{ q : q \le p \}$, như Chương 1 chỉ ra. Sàng $\langle q_1, \dots, q_n \rangle$ trên $p$ là tập mọi $r$ với $r \le q_i$ cho một $i$ nào đó. Với các tập mở, đây là tập các tập mở nằm trong một $U_i$ nào đó.
2. Trong vị nhóm $\{1, e\}$ với $ee = e$, sàng $\langle e \rangle$ là $\{e 1, e e\} = \{e\}$. Nó không chứa $1$.
3. Trong tập sắp thứ tự bộ phận các tập con của $\{1, 2, 3\}$, cho $S = \langle 12, 3 \rangle$ trên $123$, trong đó $12$ là cách viết tắt của $\{1, 2\}$. Khi đó $S$ chứa $\varnothing$, $1$, $2$, $3$ và $12$, và nó không chứa $13$, $23$ và $123$. Kéo lùi của nó theo $13 \subseteq 123$ là tập các phần tử của $S$ nằm trong $13$. Đó là $\langle 1, 3 \rangle$ trên $13$, và nó không chứa chính $13$. @fig:gtop-pullback vẽ cả hai sàng.
:::

::: figure fig:gtop-pullback {fig=f10-gtop-pullback width=0.85}
(a) Sàng $S$ trên $123$ do $12$ và $3$ sinh ra, trong tập sắp thứ tự bộ phận các tập con của $\{1, 2, 3\}$. Các tập mà $S$ chứa được tô màu, còn ba tập mà nó không chứa có màu đen. (b) Kéo lùi của $S$ theo $13 \subseteq 123$, tức là các phần tử của $S$ nằm trong $13$. Nó được sinh bởi $1 = 12 \cap 13$ và $3 = 3 \cap 13$. Chương trình tính cả hai sàng từ các định nghĩa.
:::

Trong phần 3, kéo lùi được sinh bởi các giao của các phần tử sinh với $13$. Một phạm trù tổng quát không có các giao như thế, và mệnh đề tiếp theo cho biết điều gì vẫn còn đúng.

::: proposition prop:gtop-sieve-pullback (Sàng sinh bởi một họ và kéo lùi) {lean="none: Mathlib có các sự kiện này dưới dạng các bổ đề về CategoryTheory.Sieve, và chương này không có liên kết với Lean"}
Cho $F = (f_i \colon c_i \to c)_{i \in I}$ là một họ đi vào $c$, cho $S$ và $S_k$ với $k \in K$ là các sàng trên $c$, và cho $g \colon d \to c$ và $h \colon e \to d$ là các mũi tên.

1. $\langle F \rangle$ là sàng nhỏ nhất trên $c$ chứa mỗi $f_i$. Xem như một tiền bó con của $\mathsf{y}(c)$, nó là hợp của các ảnh của các ánh xạ $\mathsf{y}(f_i) \colon \mathsf{y}(c_i) \to \mathsf{y}(c)$.
2. $1_c^* S = S$, $(gh)^* S = h^* (g^* S)$, và $g^* S = \top_d$ khi và chỉ khi $g \in S$.
3. $g^* \bigl(\bigcap_k S_k\bigr) = \bigcap_k g^* S_k$ và $g^* \bigl(\bigcup_k S_k\bigr) = \bigcup_k g^* S_k$. Nói riêng, $g^* \top_c = \top_d$ và $g^* \varnothing = \varnothing$.
4. $g^* \langle F \rangle$ là tập các mũi tên $u$ đi vào $d$ sao cho $gu$ phân tích được qua một $f_i$ nào đó. Nó chứa $\langle F' \rangle$ với mỗi họ $F'$ các mũi tên $u$ đi vào $d$ sao cho mỗi $gu$ phân tích được qua một $f_i$ nào đó.
5. Khi ta đồng nhất các sàng trên $c$ với các tiền bó con của $\mathsf{y}(c)$, sàng $g^* S$ là kéo lùi của $S$ theo $\mathsf{y}(g)$.
:::

::: proof
1. Nếu $f_i u \in \langle F \rangle$ và $v$ là một mũi tên đi vào nguồn của $u$, thì $(f_i u) v = f_i (u v) \in \langle F \rangle$. Vậy $\langle F \rangle$ là một sàng. Nó chứa $f_i = f_i 1_{c_i}$. Một sàng chứa $f_i$ thì chứa mỗi $f_i u$, nên nó chứa $\langle F \rangle$. Ánh xạ $\mathsf{y}(f_i)$ đưa $u \colon b \to c_i$ tới $f_i u$, nên ảnh của nó tại giai đoạn $b$ là tập các mũi tên $f_i u$ với $u \colon b \to c_i$. Hợp của các ảnh này theo $i$ là $\langle F \rangle(b)$, và hợp của các tiền bó con được tính tại từng giai đoạn (@prop:pshf-sub-lattice).
2. Hai quy tắc đầu nhắc lại Chương 1. Ta có $u \in (gh)^* S$ khi và chỉ khi $ghu \in S$, khi và chỉ khi $hu \in g^* S$, khi và chỉ khi $u \in h^* (g^* S)$. Nếu $g \in S$, thì $gu \in S$ với mỗi $u$ đi vào $d$, nên $g^* S = \top_d$. Nếu $g^* S = \top_d$, thì $1_d \in g^* S$, nên $g = g 1_d \in S$.
3. $u \in g^* \bigcap_k S_k$ khi và chỉ khi $gu \in S_k$ với mỗi $k$, khi và chỉ khi $u \in \bigcap_k g^* S_k$. Với hợp, lập luận giống hệt. Họ rỗng cho hai trường hợp đặc biệt.
4. Câu thứ nhất là định nghĩa của $g^*$ cùng với phần 1. Mỗi $u$ trong $F'$ nằm trong sàng $g^* \langle F \rangle$, nên theo phần 1, sàng $\langle F' \rangle$ cũng nằm trong sàng ấy.
5. Đây là phần 1 của @prop:pshf-omega-forced.
:::

Phần 4 là dạng mà ta dùng cho kéo lùi của các sàng sinh bởi một họ. Để chỉ ra rằng $g^* \langle F \rangle$ lớn, ta tìm các mũi tên $u$ đi vào $d$ sao cho mỗi $gu$ phân tích được qua họ.

Gói `examples/F10/sites` lưu một phạm trù hữu hạn bằng bảng các hợp thành của nó, và lưu một sàng bằng các bit của các mũi tên của nó. Đoạn mã dưới đây tính sàng mà một họ sinh ra.

```go file=examples/F10/sites/sites.go region=sieves
// Generate returns the sieve on c generated by the arrows fs into c: all
// composites fg with f in fs.
func (C *Cat) Generate(fs []int) Sieve {
    var S Sieve
    for _, f := range fs {
        for _, g := range C.Into(C.Dom[f]) {
            S |= 1 << uint(C.Comp[f][g])
        }
    }
    return S
}
```

## Họ tương thích

Cho $S$ là sàng của một phủ $(U_i)$ của một tập mở $U$, và cho $P$ là một tiền bó các hàm. Một họ các hàm $s_i$ trên $U_i$ trùng nhau trên các phần giao cho một hàm $s_V = s_i|_V$ trên mỗi $V \in S$, với một $i$ bất kỳ sao cho $V \subseteq U_i$. Sự trùng nhau trên $U_i \cap U_j$ nói rằng cách chọn $i$ không quan trọng. Vậy họ $(s_i)$ trở thành một họ có chỉ số là các thành viên của sàng, với một quy tắc: $s_V|_W = s_W$ khi $W \subseteq V$.

::: definition def:gtop-matching (Họ tương thích và phần tử dán) {lean="none: Mathlib có các họ tương thích dưới tên CategoryTheory.Presieve.FamilyOfElements.SieveCompatible, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó trên $\mathcal{C}$, và cho $S$ là một sàng trên $c$. Một **họ tương thích** cho $P$ trên $S$ là một họ $(x_f)_{f \in S}$ với $x_f \in P(d)$ cho mỗi $f \colon d \to c$ trong $S$, sao cho
$$ x_f \cdot g = x_{fg} \quad \text{với mỗi } f \in S \text{ và mỗi mũi tên } g \text{ đi vào nguồn của } f . $$
Một *phần tử dán* của họ là một phần tử $x \in P(c)$ với $x \cdot f = x_f$ cho mỗi $f \in S$.
:::

Với sàng rỗng có đúng một họ tương thích, đó là họ rỗng, và mỗi $x \in P(c)$ là một phần tử dán của nó. Với sàng cực đại, một họ tương thích được xác định bởi $x_{1_c}$, vì $x_f = x_{1_c f} = x_{1_c} \cdot f$. Vậy $x_{1_c}$ là phần tử dán duy nhất của nó.

Theo @prop:pshf-omega-forced, một sàng là một tiền bó. Mệnh đề tiếp theo nói rằng một họ tương thích là một ánh xạ giữa các tiền bó, và một phần tử dán là một mở rộng của ánh xạ này.

::: proposition prop:gtop-matching-map (Họ tương thích là ánh xạ đi ra từ sàng) {lean="none: phát biểu này là bổ đề Yoneda cho một sàng, và chương này không có liên kết với Lean"}
Cho $S$ là một sàng trên $c$, xem như một tiền bó con của $\mathsf{y}(c)$, và cho $P$ là một tiền bó.

1. Quy tắc $\alpha \mapsto (\alpha_d(f))_{f \in S(d)}$ là một song ánh từ các ánh xạ tiền bó $S \to P$ lên các họ tương thích cho $P$ trên $S$.
2. Cho $\alpha$ ứng với họ $(x_f)$. Khi đó các phần tử dán của $(x_f)$ tương ứng với các ánh xạ $\beta \colon \mathsf{y}(c) \to P$ mở rộng $\alpha$, qua quy tắc $\beta \mapsto \beta_c(1_c)$.

Vậy mỗi họ tương thích trên $S$ có đúng một phần tử dán khi và chỉ khi mỗi ánh xạ $S \to P$ mở rộng được theo đúng một cách lên $\mathsf{y}(c)$.
:::

::: proof
1. Một ánh xạ $\alpha \colon S \to P$ là một họ các ánh xạ $\alpha_d \colon S(d) \to P(d)$ giao hoán với phép hạn chế. Phép hạn chế trong $S$ là phép hợp thành, nên tính tự nhiên nói rằng $\alpha_e(fg) = \alpha_d(f) \cdot g$ với $f \in S(d)$ và $g \colon e \to d$. Với $x_f = \alpha_d(f)$, đây là điều kiện tương thích. Ngược lại, một họ tương thích xác định các ánh xạ $\alpha_d(f) = x_f$ thỏa mãn tính tự nhiên.
2. Theo bổ đề Yoneda (@thm:yon-lemma), mỗi ánh xạ $\beta \colon \mathsf{y}(c) \to P$ có dạng $\beta_d(f) = x \cdot f$ với đúng một $x \in P(c)$, cụ thể là $x = \beta_c(1_c)$. Ánh xạ $\beta$ mở rộng $\alpha$ khi và chỉ khi $x \cdot f = \alpha_d(f) = x_f$ với mỗi $f \in S(d)$, tức là khi và chỉ khi $x$ là một phần tử dán.
:::

Vậy câu hỏi “mỗi họ tương thích có một phần tử dán không?” là một câu hỏi về các ánh xạ giữa các tiền bó. Dạng này của điều kiện bó không nói đến phần tử, và Chương 3 dùng nó.

::: check chk:gtop-sieve-calculus
1. Trong một tập sắp thứ tự bộ phận, hãy tính $\langle q \rangle$ trên $p$ với $q \le p$. Khi nào nó bằng $\top_p$?
2. Trong vị nhóm $\{1, e\}$, hãy tính $e^* \langle e \rangle$ và $e^* \varnothing$. Hãy kiểm tra phần 2 của @prop:gtop-sieve-pullback với $g = h = e$.
3. Cho $S = \langle 12, 3 \rangle$ trên $123$ như trong @ex:gtop-generated. Hãy tính kéo lùi của $S$ theo $23 \subseteq 123$, và cho biết nó không chứa những mũi tên nào đi vào $23$.
4. Cho $P$ là một tiền bó và $S$ là một sàng trên $c$. Chỉ ra rằng với mỗi $x \in P(c)$, họ $(x \cdot f)_{f \in S}$ là tương thích.
:::
