---
title: "Các lý thuyết có chung một topos"
source: content/F10-topos-theory/10-classifying-toposes/09-clto-bridges.md
source_hash: "dbaa4cc7"
translator: agent
reviewed_by: ""
---

Hai lý thuyết có thể có cùng một topos phân loại, ngay cả khi các mô hình của chúng trong $\mathsf{Set}$ trông khác nhau. Khi đó mỗi tính chất của topos nói một điều về cả hai lý thuyết. Mục này định nghĩa quan hệ đó, và làm chi tiết một trường hợp: topos Schanuel.

## Tương đương Morita

::: definition def:clto-morita (Tương đương Morita của các lý thuyết) {lean="none: chương này không có liên kết với Lean"}
Hai lý thuyết hình học $\mathbb{T}$ và $\mathbb{T}'$ là tương đương Morita nếu có các tương đương $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \simeq \mathsf{Mod}_{\mathbb{T}'}(\mathcal{E})$, một tương đương cho mỗi topos Grothendieck $\mathcal{E}$. Các tương đương $\Phi_{\mathcal{E}}$ này giao hoán với các ảnh ngược sai khác các đẳng cấu $\Phi_{\mathcal{F}}(g^\ast M) \cong g^\ast \Phi_{\mathcal{E}}(M)$, với $g \colon \mathcal{F} \to \mathcal{E}$. Các đẳng cấu này tự nhiên theo $M$ và theo các phép biến đổi của $g$. Một họ tương đương như vậy là một **tương đương Morita của các lý thuyết**.
:::

Theo @thm:clto-classifying-topos, $\mathbb{T}$ và $\mathbb{T}'$ là tương đương Morita khi và chỉ khi $\mathsf{Set}[\mathbb{T}] \simeq \mathsf{Set}[\mathbb{T}']$. Để thấy điều này, cho $(\Phi_{\mathcal{E}})$ là một tương đương Morita, và đặt $N = \Phi_{\mathsf{Set}[\mathbb{T}]}(G_{\mathbb{T}})$. Khi đó $f \mapsto f^\ast N \cong \Phi_{\mathcal{E}}(f^\ast G_{\mathbb{T}})$ là hợp thành của hai tương đương. Vậy $(\mathsf{Set}[\mathbb{T}], N)$ có tính chất của định lý đối với $\mathbb{T}'$, và phần về tính duy nhất cho tương đương của các topos. Ngược lại, một tương đương của các topos cho
$$ \begin{aligned} \mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) & \simeq \mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}]) \\ & \simeq \mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}']) \simeq \mathsf{Mod}_{\mathbb{T}'}(\mathcal{E}) , \end{aligned} $$
một cách tự nhiên theo $\mathcal{E}$.

Tập sách A6 dùng cụm từ “tương đương Morita” cho các vành có các phạm trù môđun tương đương; hai cách dùng này không gặp nhau trong chương này. Caramello gọi một topos có hai phép trình bày như vậy là một *cầu nối* (bridge), vì một bất biến của topos mang các sự kiện từ lý thuyết này sang lý thuyết kia [@caramello2017]. @thm:clto-every-topos cho mỗi site $(\mathcal{C}, J)$ một lý thuyết. Hai site của cùng một topos cho các lý thuyết tương đương Morita.

## Topos Schanuel

Nhắc lại $\mathsf{FinInj}$ từ Chương 2, với tập các tên $\mathbb{N}_{>0}$: các tập con hữu hạn của $\mathbb{N}_{>0}$, với các đơn ánh. Phạm trù $\mathsf{FinInj}^{\mathrm{op}}$ thỏa mãn điều kiện hình vuông (@ex:gtop-fininj), nên nó có tôpô nguyên tử $J_{\mathrm{at}}$ (@def:gtop-atomic). Một mũi tên $d \to c$ của $\mathsf{FinInj}^{\mathrm{op}}$ là một đơn ánh $c \to d$. Hàm dưới đây dựng hình vuông của điều kiện, với các đơn ánh $i \colon c \to d$ và $j \colon c \to e$.

```go file=examples/F10/theories/fininj.go region=square
// Join takes injections i from c to d and j from c to e, with c = len(i)
// = len(j), and returns b and injections i2 from d to b and j2 from e to b
// with i2 i = j2 j. The set b is d together with a copy of the elements of
// e outside the image of j, as in the condition on squares for the
// opposite of finite sets with injections.
func Join(i, j []int, d, e int) (b int, i2, j2 []int) {
    i2 = make([]int, d)
    for x := range i2 {
        i2[x] = x
    }
    j2 = make([]int, e)
    hit := make([]int, e)
    for x := range hit {
        hit[x] = -1
    }
    for x, y := range j {
        hit[y] = x
    }
    b = d
    for y := 0; y < e; y++ {
        if hit[y] >= 0 {
            j2[y] = i[hit[y]] // j(x) goes where i(x) goes
        } else {
            j2[y] = b // a new element of b
            b++
        }
    }
    return b, i2, j2
}
```

**Topos Schanuel** là $\mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J_{\mathrm{at}})$. Cho $G = \operatorname{Sym}(\mathbb{N}_{>0})$, với $G_A$ là nhóm con giữ cố định mỗi điểm của một tập hữu hạn $A$, như trong Mục 3.9.

::: proposition prop:clto-schanuel-site (Topos Schanuel dưới dạng các G-tập) {lean="none: chương này không có liên kết với Lean"}
$\mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J_{\mathrm{at}}) \simeq \mathsf{B} G$.
:::

::: proof
*Kế hoạch.* Nhúng $\mathsf{FinInj}^{\mathrm{op}}$ thành một phạm trù con đầy trù mật của site $\mathcal{O}_G$ của @thm:shfs-continuous-g-sets. Sau đó dùng @thm:shfs-comparison.

Đặt $\Phi(c) = \operatorname{Inj}(c, \mathbb{N}_{>0})$, với $g \cdot \iota = g \iota$. Một đơn ánh $u \colon c \to d$ cho $G$-ánh xạ $\Phi(d) \to \Phi(c)$, $\iota \mapsto \iota u$. Hai đơn ánh bất kỳ $c \to \mathbb{N}_{>0}$ sai khác nhau một hoán vị, và nhóm con ổn định của phép bao hàm $c \subseteq \mathbb{N}_{>0}$ là $G_c$. Vậy $\Phi(c) \cong G/G_c$, một vật của $\mathcal{O}_G$.

*Đầy và trung thành.* Một $G$-ánh xạ $\phi \colon \Phi(d) \to \Phi(c)$ được xác định bởi ảnh $\kappa$ của phép bao hàm của $d$, và $G_d$ giữ cố định $\kappa$. Nếu $\kappa(x) \notin d$, thì một $g \in G_d$ nào đó di chuyển $\kappa(x)$, vì phần bù của $d$ là vô hạn. Vậy $\kappa$ đi vào $d$, và $\kappa$ là hợp thành của phép bao hàm với một đơn ánh duy nhất $u \colon c \to d$. Khi đó $\phi(g \iota_d) = g \iota_d u$, nên $\phi = \Phi(u)$.

*Trù mật.* Một nhóm con mở $U$ chứa một $G_A$ nào đó với $A$ hữu hạn. Khi đó $G/G_A \to G/U$ là ánh xạ lên, và nó sinh ra một sàng khác rỗng, sàng này phủ trong tôpô nguyên tử của $\mathcal{O}_G$.

Theo @thm:shfs-comparison, $\mathsf{Sh}(\mathcal{O}_G, J) \simeq \mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J')$, trong đó một sàng phủ đối với $J'$ khi nó sinh ra một sàng phủ của $\mathcal{O}_G$, tức là khi nó khác rỗng. Vậy $J' = J_{\mathrm{at}}$. Sau đó @thm:shfs-continuous-g-sets cho $\mathsf{B} G$.
:::

## Lý thuyết của topos Schanuel

Cho $\mathbb{T}_\infty$ là lý thuyết các tập quyết định được vô hạn trong bảng của Mục 10.2. Với một mô hình $M$ và một tập hữu hạn $c$, viết $M^{(c)} = [\![ \vec{x} . \bigwedge_{i \ne j} x_i \# x_j ]\!]_M \subseteq M^c$, với một biến $x_i$ cho mỗi $i \in c$. Trong $\mathsf{Set}$, đây là tập các đơn ánh $c \to M$.

::: theorem thm:clto-schanuel (Topos Schanuel phân loại các tập quyết định được vô hạn) {lean="none: chương này không có liên kết với Lean"}
Topos Schanuel phân loại $\mathbb{T}_\infty$. Mô hình trong một topos $\mathcal{E}$ ứng với một hàm tử phẳng liên tục $A \colon \mathsf{FinInj}^{\mathrm{op}} \to \mathcal{E}$ là $M = A(\{1\})$, với $\#$ là ảnh của $A(\{1, 2\}) \to M \times M$. Ngược lại, $A(c) \cong M^{(c)}$.
:::

::: proof
*Kế hoạch.* Phạm trù $\mathsf{FinInj}^{\mathrm{op}}$ không có đủ mọi tích thớ, nên không áp dụng được phép mở rộng khớp trái. Ta dùng @thm:gmor-continuous với các điều kiện lọc của @thm:gmor-filtering. Một topos là $\mathsf{Sh}(\mathcal{D}, K)$ với một site nào đó, và ta lập luận với các phần tử tại các giai đoạn, theo dạng được nêu ngay sau @def:gmor-filtering. “Địa phương” có nghĩa là “trên mỗi phần của một sàng phủ của giai đoạn”.

*Từ mô hình đến hàm tử.* Đặt $A_M(c) = M^{(c)}$, và cho $u \colon c \to d$ tác động bằng $(x_k)_{k \in d} \mapsto (x_{u(i)})_{i \in c}$. (F1) đúng vì $A_M(\varnothing) = 1$. Với (F2), lấy $a \in M^{(c)}$ và $a' \in M^{(c')}$. Theo tiên đề $\top \vdash x = y \vee x \# y$, một cách địa phương, một phép ghép cặp bộ phận $\pi$ giữa $c$ và $c'$ cho biết các $a_i$ nào bằng các $a'_j$ nào, và mọi cặp còn lại đều có quan hệ $\#$. Hai cặp đã ghép có chung một đầu mút sẽ cho $a'_j = a'_k$ với $a'_j \# a'_k$, nên $\pi$ là một đơn ánh bộ phận. Cho $e$ là tập có được từ $c$ bằng cách thêm vào các điểm chưa ghép của $c'$. Khi đó $(a, a')$ là ảnh của một phần tử của $M^{(e)}$ qua hai phép hạn chế. Với (F3), cho $f \ne g \colon c' \to c$ là các đơn ánh. Nếu $a \in M^{(c)}$ có $a f = a g$, thì $a_{f(k)} = a_{g(k)}$ với $f(k) \ne g(k)$, mâu thuẫn với $x \# x \vdash \bot$. Vậy bộ cân bằng là $0$, và họ rỗng phủ nó. Không cần $h$ nào, vì một đơn ánh $h$ với $h f = h g$ buộc $f = g$. Với tính liên tục, các họ có một mũi tên tạo thành một cơ sở của $J_{\mathrm{at}}$ (Mục 2.4, với @prop:gtop-basis). Một đơn ánh $c \to d$ được gửi đến một toàn cấu $M^{(d)} \to M^{(c)}$, nhờ các tiên đề “với $n$ điểm có thêm một điểm nữa”, dùng $|d| - |c|$ lần. Một đồng cấu giữ $\#$, nên nó cho một phép biến đổi.

*Từ hàm tử đến mô hình.* Cho $A$ là liên tục và lọc. Đặt $M = A(\{1\})$, và cho $\#$ là ảnh của $A(\{1, 2\})$ qua hai ánh xạ cho bởi $1 \mapsto 1$ và $1 \mapsto 2$. Cho $\iota_i \colon \{1\} \to c$ chọn $i$.

1. *Không phản xạ.* Giao của đường chéo với $\#$ là ảnh của bộ cân bằng của hai ánh xạ $A(\{1, 2\}) \to M$. Theo (F3) và lập luận ở trên, bộ cân bằng này là $0$.
2. *Quyết định được.* Theo (F2) cho $\{1\}$ và $\{1\}$, một cách địa phương, một cặp $(x, y)$ đến từ một $e$ nào đó và $u, u' \colon \{1\} \to e$. Nếu $u = u'$, thì $x = y$. Nếu không, cặp đó đến từ $A(\{1, 2\})$, nên $x \# y$.
3. *$A(c) \to M^c$ là đơn cấu.* Cho $a, b \in A(c)$ có $A(\iota_i) a = A(\iota_i) b$ với mọi $i$. Theo (F2), một cách địa phương, $a = A(u) z$ và $b = A(u') z$ với một $z \in A(e)$ và $u, u' \colon c \to e$ nào đó. Theo (F3) cho cặp $u \iota_i$, $u' \iota_i$, một cách địa phương, $u \iota_i = u' \iota_i$, vì nếu không thì bộ cân bằng là $0$. Vậy một cách địa phương, $u = u'$ và $a = b$.
4. *Ảnh là $M^{(c)}$.* Mỗi cặp $i \ne j$ cho một đơn ánh $\{1, 2\} \to c$, nên ảnh nằm trong $M^{(c)}$. Với $c = \varnothing$, ta cần $A(\varnothing) \cong 1 = M^{(\varnothing)}$. Theo (F1), một cách địa phương, có một $a \in A(d)$ nào đó, và hạn chế của nó dọc theo đơn ánh rỗng nằm trong $A(\varnothing)$. Vậy $A(\varnothing) \to 1$ là toàn cấu, và nó là đơn cấu theo phần 3. Ngược lại, thêm các điểm của $c$ từng điểm một. Cho trước $a \in A(c')$ và $x \in M$ sao cho $x \# a_i$ với mỗi $i$, (F2) cho, một cách địa phương, $z \in A(e)$ với $u \colon c' \to e$ và $u' \colon \{1\} \to e$. Nếu $u'(1) = u(i)$, thì $x = a_i$, mâu thuẫn với phần 1. Vậy $u$ và $u'$ cho một đơn ánh $c' \cup \{k\} \to e$, và hạn chế của $z$ dọc theo nó có các thành phần $(a, x)$.
5. *Vô hạn.* Theo phần 2, một cách địa phương, một bộ $x_1, \dots, x_n$ là một bộ đơn ánh có lặp lại. Tính liên tục đối với phép bao hàm của $c$ vào $c \cup \{k\}$ làm cho $A(c \cup \{k\}) \to A(c)$ là toàn cấu. Theo phần 4, điều này cho một $y$ sao cho $y \# x_i$ với mỗi $i$.

Theo các phần 3 và 4, $A \cong A_M$. Một phép biến đổi $\alpha$ được xác định bởi $\alpha_{\{1\}}$, vì mỗi $A(c) \to M^c$ là đơn cấu, và tính tự nhiên tại $\{1, 2\}$ cho thấy $\alpha_{\{1\}}$ giữ $\#$.
:::

Vậy $\mathbb{T}_\infty$ và lý thuyết $\mathbb{T}_{\mathsf{FinInj}^{\mathrm{op}}, J_{\mathrm{at}}}$ của @thm:clto-every-topos là tương đương Morita. Theo @prop:clto-schanuel-site, một lý thuyết thứ ba cũng vậy, đó là lý thuyết các $G$-tập liên tục được trình bày bởi site $\mathcal{O}_G$. @fig:clto-bridge vẽ cầu nối. Trong $\mathsf{Set}$, một cặp điểm của $M^{(m)} \times M^{(n)}$ rơi vào một trong $\sum_k \binom{m}{k} \binom{n}{k} k!$ mẫu, mỗi mẫu ứng với một phép ghép cặp bộ phận. Hàm `Matchings` đếm chúng. Các phép thử kiểm tra rằng đây là số quỹ đạo của nhóm hữu hạn $S_N$ trên các cặp đơn ánh $[m] \to [N]$ và $[n] \to [N]$, với $N \ge m + n$ và $m + n \le 5$.

::: figure fig:clto-bridge {fig=f10-clto-bridge width=0.9}
Topos Schanuel như một cầu nối. Ở giữa là topos. Bên trái là site $\mathsf{FinInj}^{\mathrm{op}}$ của nó với tôpô nguyên tử, và lý thuyết các tập quyết định được vô hạn. Bên phải là site $\mathcal{O}_G$ của nhóm các hoán vị của $\mathbb{N}_{>0}$. Dưới mỗi bên là cùng một số đếm: $7$ mẫu cho hai cặp điểm phân biệt, và $7$ quỹ đạo của $G$ trên các cặp gồm hai cặp. Chương trình kiểm tra cả hai số đếm bằng công thức $\sum_k \binom{2}{k}^2 k!$.
:::

::: check chk:clto-bridges
1. Liệt kê $7$ mẫu của một cặp gồm hai cặp đơn ánh $(a_1, a_2)$ và $(b_1, b_2)$.
2. Mô tả mô hình generic của $\mathbb{T}_\infty$ như một $G$-tập, với quan hệ $\#$ của nó.
:::
