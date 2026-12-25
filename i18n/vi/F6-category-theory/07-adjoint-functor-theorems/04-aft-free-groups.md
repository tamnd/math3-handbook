---
title: Nhóm tự do không cần từ
source: content/F6-category-theory/07-adjoint-functor-theorems/04-aft-free-groups.md
source_hash: "5439b6dd"
translator: agent
reviewed_by: ""
---

Hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ có một liên hợp trái, nhóm tự do. A3 đã dựng nó từ các từ rút gọn (A3, Chương 11). Mục này dựng nó bằng @thm:aft-general, hoàn toàn không dùng từ. Đầu vào duy nhất là một cận về cỡ của một nhóm sinh bởi một tập.

## Một cận về cỡ

::: proposition prop:aft-size-bound (Cỡ của một nhóm con sinh bởi một tập)
Cho $H$ là một nhóm, cho $T \subseteq H$, và đặt $\kappa = \max(|T|, \aleph_0)$. Khi đó nhóm con $\langle T \rangle$ có nhiều nhất $\kappa$ phần tử.
:::

::: proof
Theo @prop:cos-words, mỗi phần tử của $\langle T \rangle$ là một tích $t_1^{\epsilon_1} \cdots t_n^{\epsilon_n}$ với $n \ge 0$, $t_i \in T$ và $\epsilon_i = \pm 1$. Cho $A_n$ là tập các tích như vậy có độ dài $n$. Nó là ảnh của $(T \times \{1, -1\})^n$. Theo @thm:crd-hessenberg, $|T \times \{1, -1\}| \le \kappa \cdot \kappa = \kappa$, và theo quy nạp theo $n$, $|A_n| \le \kappa^n = \kappa$ với $n \ge 1$. Ngoài ra $|A_0| = 1$. Theo @thm:crd-union-bound, $|\langle T \rangle| = |\bigcup_n A_n| \le \aleph_0 \cdot \kappa = \kappa$.
:::

::: lean prop:aft-size-bound
:::

Cận này là tốt nhất theo cả hai nghĩa. Nhóm tự do trên một tập hữu hạn khác rỗng là vô hạn đếm được, nên cần có $\aleph_0$. Một tập $T$ gồm $\kappa$ phần tử phân biệt cho ít nhất $\kappa$ phần tử, nên cần có $|T|$.

## Nhóm tự do theo định lý tổng quát

Một tập nghiệm phải là một tập. Các nhóm có cỡ nhiều nhất $\kappa$ lập thành một lớp thực sự, nhưng mỗi nhóm trong số đó đẳng cấu với một nhóm có các phần tử nằm trong một tập cố định $M$ với $|M| = \kappa$. Để chuyển một cấu trúc nhóm, cho $K$ là một nhóm và $\beta \colon K \to A$ là một song ánh lên một tập $A$. Khi đó $a \cdot b = \beta(\beta^{-1}(a) \, \beta^{-1}(b))$ biến $A$ thành một nhóm, và $\beta$ thành một đẳng cấu.

::: proposition prop:aft-free-group (Nhóm tự do tồn tại)
Hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ có một liên hợp trái.
:::

::: proof
Phạm trù $\mathsf{Grp}$ đầy đủ và $U$ bảo toàn giới hạn, theo @prop:lim-grp-creates. Cho $S$ là một tập, đặt $\kappa = \max(|S|, \aleph_0)$, và cho $M$ là một tập với $|M| = \kappa$. Cho $\Sigma$ là tập các cặp $(H, f)$ gồm một nhóm $H$ có tập nền là một tập con của $M$ và một ánh xạ $f \colon S \to H$. Một cấu trúc nhóm trên $A \subseteq M$ là một ánh xạ $A \times A \to A$, nên $\Sigma$ là một tập.

Cho $g \colon S \to K$ là một ánh xạ vào một nhóm $K$, và đặt $K' = \langle g(S) \rangle$. Theo @prop:aft-size-bound, $|K'| \le \kappa$, nên có một song ánh $\beta$ từ $K'$ lên một tập con $A$ của $M$. Chuyển cấu trúc nhóm của $K'$ sang $A$, gọi $H$ là kết quả và đặt $f = \beta \circ g$. Khi đó $(H, f) \in \Sigma$, và $g = \varphi \circ f$ với $\varphi$ là hợp thành của $\beta^{-1}$ và phép bao hàm $K' \to K$. Vậy $\Sigma$ là một tập nghiệm tại $S$, và @thm:aft-general cho một liên hợp trái.
:::

::: lean prop:aft-free-group
:::

Ở đây chứng minh của @thm:aft-general có thể được làm tường minh. Đặt $P = \prod_{(H, f) \in \Sigma} H$, và cho $p \colon S \to P$ là ánh xạ có các thành phần $f$. Đặt $F = \langle p(S) \rangle \subseteq P$. Với một ánh xạ $g \colon S \to K$, chọn $(H, f)$ và $\varphi$ như trong chứng minh. Khi đó thu hẹp của $\varphi \circ \pi_{(H, f)}$ lên $F$ là một đồng cấu gửi $p(s)$ tới $g(s)$. Hai đồng cấu trùng nhau trên $p(S)$ thì trùng nhau trên $F$. Vậy $(F, p)$ là một mũi tên phổ dụng từ $S$ tới $U$.

Ánh xạ $p$ là đơn ánh. Với $s \ne t$, có một cặp $(H, f) \in \Sigma$ với $H \cong \mathbb{Z}/2$, $f(s) = 1$ và $f(t) = 0$. Khi đó các thành phần của $p(s)$ và $p(t)$ tại $(H, f)$ khác nhau.

Nhóm tự do $F(S)$ gồm các từ rút gọn cũng là một mũi tên phổ dụng từ $S$ tới $U$ (@thm:pres-universal). Theo @thm:adj-unique, nó đẳng cấu với $\langle p(S) \rangle$, qua đẳng cấu gửi mỗi chữ cái $s$ tới $p(s)$. Hai cách dựng cho thấy những điều khác nhau. Các từ cho một dạng chuẩn và giải bài toán từ. Tích cho thấy một nhóm tự do nhúng được vào một tích các nhóm, và hai phần tử khác nhau của $F(S)$ có ảnh khác nhau trong một nhóm nào đó sinh bởi nhiều nhất $|S|$ phần tử.

@fig:aft-free-group cho thấy tập nghiệm trong một trường hợp hữu hạn. Có $36$ ánh xạ từ một tập hai phần tử tới $S_3$, và mỗi ánh xạ phân tích qua nhóm con sinh bởi ảnh của nó.

::: figure fig:aft-free-group {fig=f6-aft-free-group width=0.95}
Các ánh xạ từ một tập hai phần tử tới $S_3$, xếp theo nhóm con mà chúng sinh ra. Một ánh xạ $f$ từ $S = \{a, b\}$ tới một nhóm $G$ phân tích qua nhóm con của $G$ sinh bởi $f(a)$ và $f(b)$. Bên trái: phép phân tích này, với phép bao hàm nhóm con $\langle f(S) \rangle$ vào $G$. Bên phải: các nhóm con của $S_3$ theo biểu đồ Hasse của chúng, mỗi nhóm con kèm số ánh xạ $S \to S_3$ có ảnh sinh ra nó. Các số này là $1$ cho nhóm tầm thường, $3$ cho mỗi nhóm con trong ba nhóm con cấp $2$, $8$ cho nhóm thay phiên $A_3$ và $18$ cho chính $S_3$. Chương trình duyệt qua $36$ ánh xạ, tính nhóm con sinh bởi mỗi ảnh, và kiểm tra các số này. Nó cũng kiểm tra rằng mỗi ánh xạ trong $18$ ánh xạ lên một cặp sinh mở rộng thành đúng một đồng cấu từ nhóm tự do, bằng cách tính giá trị các từ rút gọn có độ dài nhiều nhất $3$.
:::

## Cùng một chứng minh cho các đại số khác

Chứng minh của @prop:aft-free-group dùng ba sự kiện: phạm trù là đầy đủ, hàm tử quên bảo toàn giới hạn, và một cấu trúc sinh bởi một tập có cỡ bị chặn. Ba sự kiện này cũng đúng cho nhiều đại số khác.

::: proposition prop:aft-abelianization (Abel hóa tồn tại)
Phép bao hàm $I \colon \mathsf{Ab} \to \mathsf{Grp}$ có một liên hợp trái.
:::

::: proof
Một tích các nhóm abel là abel, và một nhóm con của một nhóm abel cũng vậy. Vậy các tích và các bộ cân bằng trong $\mathsf{Grp}$ của các nhóm abel nằm trong $\mathsf{Ab}$, và chúng là các tích và các bộ cân bằng ở đó, vì $\mathsf{Ab}$ là một phạm trù con đầy. Theo @thm:lim-products-equalizers, $\mathsf{Ab}$ đầy đủ, và $I$ bảo toàn giới hạn, vì các giới hạn của nó được dựng từ các tích và các bộ cân bằng theo cùng một cách trong cả hai phạm trù.

Cho $G$ là một nhóm. Một đồng cấu $f \colon G \to A$ vào một nhóm abel phân tích qua ảnh $f(G)$ của nó, một nhóm abel có nhiều nhất $|G|$ phần tử. Vậy các cặp $(B, f)$ gồm một nhóm abel $B$ có tập nền là một tập con của $G$ và một đồng cấu $f \colon G \to B$ lập thành một tập nghiệm tại $G$. Theo @thm:aft-general, $I$ có một liên hợp trái.
:::

::: lean prop:aft-abelianization
:::

Theo @thm:adj-unique, liên hợp trái này là $G \mapsto G^{\mathrm{ab}}$ của @prop:adj-abelianization. Cùng lập luận đó cho [[free-abelian-group|nhóm abel tự do]], và [[free-module|môđun tự do]] trên một vành $R$: một môđun con sinh bởi một tập $T$ có nhiều nhất $\max(|T|, |R|, \aleph_0)$ phần tử. Nó cũng cho vành tự do và vị nhóm tự do, mà không cần mô tả các phần tử của chúng. Trong mỗi trường hợp, @thm:aft-general chứng minh sự tồn tại, và một lập luận riêng tìm ra dạng chuẩn.

Các đại số của @sec:aft-question là ngoại lệ. Các đại số Boole đầy đủ có các phép toán vô hạn ngôi, và đại số con đầy đủ sinh bởi một tập đếm được không có cận nào về cỡ, theo @thm:aft-gaifman-hales. Vậy không tồn tại tập nghiệm nào, và không tồn tại đại số Boole đầy đủ tự do trên $\mathbb{N}$.

## Tập nghiệm trong các nhóm hữu hạn

Với một nhóm hữu hạn $G$ và một tập $\{1, \dots, k\}$, gói `aft` liệt kê các nhóm con $\langle f(1), \dots, f(k) \rangle$ với mọi ánh xạ $f \colon \{1, \dots, k\} \to G$. Các nhóm con này, cùng với các ánh xạ vào chúng, lập thành một tập nghiệm cho các ánh xạ từ $\{1, \dots, k\}$ tới $G$.

::: algorithm alg:aft-solution-set (Tập nghiệm của các ánh xạ từ một tập hữu hạn tới một nhóm hữu hạn)
1. với mỗi ánh xạ $f \colon \{1, \dots, k\} \to G$, theo thứ tự của một đồng hồ đo đường
2. | tính $H = \langle f(1), \dots, f(k) \rangle$, là bao đóng của $\{e\}$ dưới phép nhân trái với mỗi $f(i)$
3. | nếu $H$ có trong danh sách thì cộng $1$ vào số đếm của nó; nếu không thì thêm $H$ vào danh sách với số đếm $1$
:::

::: lean alg:aft-solution-set
:::

Trong một nhóm hữu hạn, một tập con khác rỗng đóng với phép nhân là một nhóm con, vì $g^{-1}$ là một lũy thừa của $g$. Vậy bước 2 tính được $\langle f(1), \dots, f(k) \rangle$. Có $|G|^k$ ánh xạ, và bước 2 tốn $O(k \, |G|)$ phép nhân cho mỗi ánh xạ, nên thuật toán tốn $O(k \, |G|^{k+1})$ phép nhân. Đây là vòng lặp.

```go file=examples/F6/aft/aft.go region=solution
for {
    gens := make([]perm.Perm, k)
    for i, j := range f {
        gens[i] = G.Elems[j]
    }
    h := Generated(n, gens)
    key := ""
    for _, s := range h {
        key += s + ";"
    }
    if i, ok := index[key]; ok {
        count[i]++
    } else {
        index[key] = len(subgroups)
        subgroups = append(subgroups, h)
        count = append(count, 1)
    }
    i := 0 // the next map, in the order of an odometer
    for i < k && f[i] == len(G.Elems)-1 {
        f[i] = 0
        i++
    }
    if i == k {
        break
    }
    f[i]++
}
```

Các phép thử kiểm tra các số trong @fig:aft-solution-set và @fig:aft-free-group. Với $G = S_3$ và $k = 1$ có $5$ nhóm con, với các cấp $1, 2, 2, 2, 3$. Với $k = 2$ có $6$ nhóm con, với các số đếm $1, 3, 3, 3, 8, 18$. Với $G = S_4$ và $k = 2$, $576$ ánh xạ sinh ra các nhóm con có cấp chia hết $24$, và một số ánh xạ sinh ra toàn bộ $S_4$.

::: check chk:aft-free-groups
1. Cho $T$ là một tập con đếm được của một nhóm. $\langle T \rangle$ có thể lớn tới mức nào?
2. Trong chứng minh của @prop:aft-free-group, vì sao $\Sigma$ không thể là lớp của mọi cặp $(H, f)$ với $|H| \le \kappa$?
3. Có bao nhiêu ánh xạ $\{a, b\} \to \mathbb{Z}/2 \times \mathbb{Z}/2$ có ảnh sinh ra toàn bộ nhóm?
:::
