---
title: "Suy diễn hình học"
source: content/F10-topos-theory/10-classifying-toposes/03-clto-deduction.md
source_hash: "3337e8d0"
translator: agent
reviewed_by: ""
---

Một lý thuyết chứng minh được nhiều dãy suy diễn hơn các tiên đề của nó. Mục này cho các quy tắc suy diễn của logic hình học, chứng minh rằng chúng đúng đắn trong mỗi topos Grothendieck, và đưa mỗi công thức về một dạng chuẩn tắc.

## Các quy tắc

Cố định một bộ ký hiệu $\Sigma$. Các quy tắc dưới đây suy dẫn các dãy suy diễn hình học. Một quy tắc có vạch kép được dùng theo cả hai chiều.

1. *Cấu trúc.* $\varphi \vdash_{\vec{x}} \varphi$. Từ $\varphi \vdash_{\vec{x}} \psi$ và $\psi \vdash_{\vec{x}} \chi$ suy ra $\varphi \vdash_{\vec{x}} \chi$. Từ $\varphi \vdash_{\vec{x}} \psi$ suy ra $\varphi[\vec{t}/\vec{x}] \vdash_{\vec{y}} \psi[\vec{t}/\vec{x}]$, với các hạng thức $\vec{t}$ trong ngữ cảnh $\vec{y}$.
2. *Đẳng thức.* $\top \vdash_{x} x = x$, và $(\vec{x} = \vec{y}) \wedge \varphi \vdash_{\vec{z}} \varphi[\vec{y}/\vec{x}]$, trong đó $\vec{z}$ chứa các biến của $\vec{x}$, $\vec{y}$ và $\varphi$.
3. *Phép giao.* $\varphi \vdash_{\vec{x}} \top$, $\varphi \wedge \psi \vdash_{\vec{x}} \varphi$ và $\varphi \wedge \psi \vdash_{\vec{x}} \psi$. Từ $\varphi \vdash_{\vec{x}} \psi$ và $\varphi \vdash_{\vec{x}} \chi$ suy ra $\varphi \vdash_{\vec{x}} \psi \wedge \chi$.
4. *Phép hợp.* $\varphi_j \vdash_{\vec{x}} \bigvee_{i \in I} \varphi_i$ với mỗi $j \in I$. Từ $\varphi_i \vdash_{\vec{x}} \psi$ với mọi $i \in I$ suy ra $\bigvee_{i \in I} \varphi_i \vdash_{\vec{x}} \psi$.
5. *Tồn tại.* Với $y$ không có trong $\vec{x}$: $\varphi \vdash_{\vec{x}, y} \psi$ đúng khi và chỉ khi $\exists y \, \varphi \vdash_{\vec{x}} \psi$ đúng. Ở đây $y$ không tự do trong $\psi$. Quy tắc này có vạch kép.
6. *Luật phân phối.* $\varphi \wedge \bigvee_{i} \psi_i \vdash_{\vec{x}} \bigvee_{i} (\varphi \wedge \psi_i)$.
7. *Luật Frobenius.* $\varphi \wedge \exists y \, \psi \vdash_{\vec{x}} \exists y \, (\varphi \wedge \psi)$, với $y$ không có trong $\vec{x}$.

Trong các quy tắc này, $\varphi[\vec{t}/\vec{x}]$ trước hết đổi tên các biến ràng buộc của $\varphi$ sao cho không biến nào trong số đó xuất hiện trong $\vec{t}$, như trong @def:intl-interpretation, phần 5. Sau đó nó đặt $t_i$ vào chỗ mỗi biến tự do $x_i$.

Các quy tắc 1 đến 3 và quy tắc tồn tại là các quy tắc của Chương 6 (@def:intl-deduction). Quy tắc 4 thay cho các quy tắc nhị phân của $\vee$. Trong Chương 6, các luật 6 và 7 suy ra từ các quy tắc của $\Rightarrow$. Ở đây không có $\Rightarrow$, nên ta lấy chúng làm quy tắc. Một lý thuyết $\mathbb{T}$ *chứng minh* một dãy suy diễn $\sigma$, viết là $\mathbb{T} \vdash \sigma$, nếu có một phép suy dẫn từ các tiên đề của $\mathbb{T}$ kết thúc ở $\sigma$. Quy tắc 4 có một tiền đề cho mỗi $i \in I$, nên một phép suy dẫn là một cây có cơ sở (well-founded) có thể phân nhánh vô hạn. Ta viết $\varphi \dashv\vdash_{\vec{x}} \psi$ nếu cả hai dãy suy diễn đều chứng minh được.

Một vài quy tắc suy ra ngay. Từ $\exists y \, \psi \vdash_{\vec{x}} \exists y \, \psi$, quy tắc 5 cho $\psi \vdash_{\vec{x}, y} \exists y \, \psi$. Vậy $\varphi \vdash_{\vec{x}, y} \psi$ cho $\exists y \, \varphi \vdash_{\vec{x}} \exists y \, \psi$. Theo cùng cách, $\wedge$ và $\bigvee$ bảo toàn $\vdash$ theo từng đối số. Đổi tên một biến ràng buộc cho một công thức tương đương chứng minh được, theo các quy tắc 1 và 5.

## Tính đúng đắn

::: theorem thm:clto-soundness (Tính đúng đắn của logic hình học) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{T}$ là một lý thuyết hình học, và cho $M$ là một mô hình của $\mathbb{T}$ trong một topos Grothendieck $\mathcal{E}$. Mỗi dãy suy diễn mà $\mathbb{T}$ chứng minh được là hằng đúng trong $M$.
:::

::: proof
*Kế hoạch.* Ta chứng minh rằng mỗi quy tắc gửi các dãy suy diễn hằng đúng trong $M$ đến một dãy suy diễn hằng đúng trong $M$. Khi đó phép quy nạp trên phép suy dẫn có cơ sở cho khẳng định. Các bước mới là các quy tắc 4, 6 và 7.

Trước hết, @prop:intl-substitution đúng với các công thức hình học. Chứng minh của nó cần thêm một trường hợp: một ánh xạ $t$ thỏa mãn $t^{-1}(\bigvee_i A_i) = \bigvee_i t^{-1}(A_i)$. Để thấy điều này, viết $\bigvee_i A_i$ thành ảnh của $\coprod_i A_i \to X$. Theo phần 3 của @lem:etop-epi-stable, $t^{-1}$ của ảnh này là ảnh của kéo lùi của $\coprod_i A_i \to X$ theo $t$. Phép kéo lùi theo $t$ là một liên hợp trái (@thm:etop-pullback-functor), nên nó bảo toàn mọi đối tích. Trong một topos Grothendieck, các đối tích của một topos lát cắt $\mathcal{E}/X$ được lập trong $\mathcal{E}$. Vậy kéo lùi đó là $\coprod_i t^{-1}(A_i)$, và ảnh của nó là $\bigvee_i t^{-1}(A_i)$.

Các quy tắc 1, 2, 3 và 5 là hằng đúng trong $M$ theo chứng minh của @thm:intl-soundness, chứng minh này chỉ dùng @prop:intl-substitution và phép liên hợp $\exists_\pi \dashv \pi^{-1}$. Quy tắc 4 đúng vì $\bigvee_i A_i$ là cận trên nhỏ nhất trong $\operatorname{Sub}(X)$.

*Quy tắc 6.* Cho $a \colon A \rightarrowtail X$ là nghĩa của $\varphi$, và $B_i$ là nghĩa của $\psi_i$. Với một đơn cấu $a$ và một vật con $C$ của $X$, $A \wedge C = \exists_a a^{-1}(C)$. Theo trường hợp trên, $a^{-1}(\bigvee_i B_i) = \bigvee_i a^{-1}(B_i)$ trong $\operatorname{Sub}(A)$. Ánh xạ $\exists_a$ là một liên hợp trái, nên nó bảo toàn các phép hợp. Vậy $A \wedge \bigvee_i B_i = \bigvee_i (A \wedge B_i)$.

*Quy tắc 7.* Cho $\pi \colon X \times Y \to X$ là phép chiếu, $A \in \operatorname{Sub}(X)$ và $B \in \operatorname{Sub}(X \times Y)$. Hình vuông với $a \times 1_Y$ và $\pi$ là một tích thớ. Vậy theo @lem:intl-beck-chevalley,
$$ A \wedge \exists_\pi B = \exists_a a^{-1} \exists_\pi B = \exists_a \exists_{\pi'} (a \times 1_Y)^{-1} B = \exists_\pi \exists_{a \times 1_Y} (a \times 1_Y)^{-1} B = \exists_\pi (\pi^{-1} A \wedge B) , $$
trong đó $\pi' \colon A \times Y \to A$ là phép chiếu và $\pi (a \times 1_Y) = a \pi'$.
:::

## Dạng chuẩn tắc

Một công thức $\{\vec{x} . \varphi\}$ có *dạng chuẩn tắc chính quy* nếu $\varphi = \exists y_1 \cdots \exists y_k \, (\alpha_1 \wedge \dots \wedge \alpha_m)$ với các $\alpha_j$ nguyên tử, trong đó $k, m \ge 0$.

::: lemma lem:clto-normal-form (Dạng chuẩn tắc của các công thức hình học) {lean="none: chương này không có liên kết với Lean"}
Mỗi công thức hình học $\{\vec{x} . \varphi\}$ tương đương chứng minh được, không cần tiên đề nào, với một phép hợp $\bigvee_{i \in I} \rho_i$ của các công thức có dạng chuẩn tắc chính quy trong ngữ cảnh $\vec{x}$. Nếu $\varphi$ mạch lạc, thì có thể lấy $I$ hữu hạn. Các công thức có dạng chuẩn tắc chính quy trong ngữ cảnh $\vec{x}$ tạo thành một tập $\mathrm{Reg}(\vec{x})$. Với một lý thuyết hình học $\mathbb{T}$, đặt $S_\varphi = \{\rho \in \mathrm{Reg}(\vec{x}) : \mathbb{T} \vdash (\rho \vdash_{\vec{x}} \varphi)\}$. Khi đó $\varphi \dashv\vdash_{\vec{x}} \bigvee S_\varphi$ trong $\mathbb{T}$, và $\varphi \dashv\vdash_{\vec{x}} \psi$ khi và chỉ khi $S_\varphi = S_\psi$.
:::

::: proof
*Kế hoạch.* Quy nạp theo $\varphi$, với các quy tắc của $\bigvee$, luật phân phối và luật Frobenius.

Một công thức nguyên tử có dạng chuẩn tắc chính quy, với $k = 0$ và $m = 1$, và $\top$ cũng vậy, với $k = m = 0$. Một phép hợp của các phép hợp là một phép hợp, theo quy tắc 4. Với $\exists w \, \bigvee_i \rho_i$, ta chỉ ra $\exists w \, \bigvee_i \rho_i \dashv\vdash_{\vec{x}} \bigvee_i \exists w \, \rho_i$. Từ trái sang phải, $\rho_i \vdash_{\vec{x}, w} \exists w \, \rho_i$ với mỗi $i$. Quy tắc 4 gộp các dãy suy diễn này, và quy tắc 5 ràng buộc $w$. Từ phải sang trái, $\rho_i \vdash_{\vec{x}, w} \bigvee_j \rho_j$, rồi đến quy tắc 5 và quy tắc 4.

Với $\varphi \wedge \psi$, cho $\varphi \dashv\vdash \bigvee_i \exists \vec{y}_i \, \alpha_i$ và $\psi \dashv\vdash \bigvee_j \exists \vec{z}_j \, \beta_j$, trong đó $\alpha_i$ và $\beta_j$ là các phép giao hữu hạn của các nguyên tử. Đổi tên các biến ràng buộc sao cho không $\vec{y}_i$ nào có biến chung với một $\vec{z}_j$ hoặc với $\vec{x}$. Luật phân phối, dùng hai lần, cho $\varphi \wedge \psi \dashv\vdash \bigvee_{i, j} (\exists \vec{y}_i \, \alpha_i \wedge \exists \vec{z}_j \, \beta_j)$. Chiều ngược lại của mỗi bước là quy tắc 4 cùng quy tắc 3. Luật Frobenius, dùng một lần cho mỗi biến ràng buộc, cho $\exists \vec{y}_i \, \alpha_i \wedge \exists \vec{z}_j \, \beta_j \dashv\vdash \exists \vec{y}_i \, \exists \vec{z}_j \, (\alpha_i \wedge \beta_j)$. Chiều ngược lại đúng vì $\exists$ là đơn điệu.

Mỗi bước giữ một tập chỉ số hữu hạn là hữu hạn. Một công thức có dạng chuẩn tắc chính quy là một xâu hữu hạn. Các ký tự của nó là các ký hiệu của $\Sigma$, các phép nối và các biến lấy từ một danh sách đếm được cố định cho mỗi loại, sau khi đổi tên. Vậy các công thức này tạo thành một tập $\mathrm{Reg}(\vec{x})$.

Cho $\varphi \dashv\vdash_{\vec{x}} \bigvee_i \rho_i$ là một dạng chuẩn tắc. Mỗi $\rho_i$ thuộc $S_\varphi$, nên $\varphi \vdash \bigvee S_\varphi$. Quy tắc 4 cho $\bigvee S_\varphi \vdash \varphi$. Vậy $S_\varphi = S_\psi$ cho $\varphi \dashv\vdash \psi$, và chiều ngược lại là quy tắc cắt.
:::

@lem:clto-normal-form khắc phục nhược điểm của quy tắc 3 của @def:clto-geometric-formula. Lớp mọi công thức tương đương với $\varphi$ là một lớp thực sự, vì nó chứa $\varphi \vee \bigvee_{i \in I} \bot$ với mỗi tập $I$. Ta để tập $S_\varphi$ đại diện cho lớp đó. Vậy các lớp trong một ngữ cảnh tạo thành một tập có cỡ nhiều nhất là $2^{|\mathrm{Reg}(\vec{x})|}$. Phạm trù của Mục 10.4 có các lớp này làm vật, và nó nhỏ.

::: example ex:clto-normal-form (Một công thức lồng nhau)
Cho $\varphi = \exists y \, (R(x, y) \wedge (S(y) \vee \exists z \, T(y, z)))$ trong ngữ cảnh $x$. Luật phân phối dưới $\exists y$ cho $\exists y \, ((R(x, y) \wedge S(y)) \vee (R(x, y) \wedge \exists z \, T(y, z)))$. Tiếp theo, $\exists y$ đi qua phép hợp. Cuối cùng, luật Frobenius đưa $\exists z$ ra khỏi phép giao:
$$ \varphi \dashv\vdash_{x} \exists y \, (R(x, y) \wedge S(y)) \vee \exists y \, \exists z \, (R(x, y) \wedge T(y, z)) . $$
@fig:clto-normal-form vẽ hai cây. Phép thử `TestNestedAll` kiểm tra sự tương đương này trong mỗi cấu trúc có nhiều nhất hai phần tử.
:::

::: figure fig:clto-normal-form {fig=f10-clto-normal-form width=0.9}
Bên trái là cây của công thức lồng nhau $\exists y \, (R(x, y) \wedge (S(y) \vee \exists z \, T(y, z)))$, với phép hợp ở giữa. Bên phải là dạng chuẩn tắc của nó: một phép hợp ở gốc và hai công thức chính quy bên dưới. Các mũi tên đánh dấu chỗ luật phân phối và luật Frobenius tác động. Chương trình dựng cả hai cây từ công thức và kiểm tra rằng cây bên phải có đúng một phép hợp, ở gốc của nó.
:::

Gói `examples/F10/theories` tính dạng chuẩn tắc. Hàm dưới đây đi theo chứng minh. Trước hết nó đổi tên các biến ràng buộc cho khác nhau, rồi nó xử lý từng phép nối.

```go file=examples/F10/theories/formula.go region=normal
// NormalForm returns regular formulas whose disjunction is provably
// equivalent to f, by the distributive law and the Frobenius law. It
// first renames the bound variables, so that they differ from each other
// and from the free variables. Then blocks of "there is" can be joined.
func NormalForm(f Formula) []Regular {
    used := map[string]bool{}
    for _, x := range Free(f) {
        used[x] = true
    }
    return nf(alpha(f, map[string]string{}, used))
}

func nf(f Formula) []Regular {
    switch f.Kind {
    case Atom:
        return []Regular{{Atoms: []Formula{f}}}
    case Top:
        return []Regular{{}} // one disjunct: the empty conjunction
    case Bot:
        return nil // no disjunct: the empty disjunction
    case Or:
        var out []Regular
        for _, s := range f.Subs {
            out = append(out, nf(s)...)
        }
        return out
    case Exists: // ∃v ⋁ r = ⋁ ∃v r
        var out []Regular
        for _, r := range nf(f.Subs[0]) {
            out = append(out, Regular{Bound: append([]string{f.Var}, r.Bound...), Atoms: r.Atoms})
        }
        return out
    }
    out := []Regular{{}} // And: distributive law, then Frobenius
    for _, s := range f.Subs {
        parts := nf(s)
        var next []Regular
        for _, a := range out {
            for _, b := range parts {
                next = append(next, Regular{
                    Bound: append(append([]string{}, a.Bound...), b.Bound...),
                    Atoms: append(append([]Formula{}, a.Atoms...), b.Atoms...),
                })
            }
        }
        out = next
    }
    return out
}
```

Phép thử `TestRandom` dựng 3000 công thức ngẫu nhiên. Trong các cấu trúc ngẫu nhiên có nhiều nhất ba phần tử, nó so sánh giá trị chân lý của mỗi công thức với giá trị chân lý của dạng chuẩn tắc của công thức đó.

::: check chk:clto-deduction
1. Đưa $(P \vee Q) \wedge (P' \vee Q')$ về dạng chuẩn tắc, với $P, Q, P', Q'$ nguyên tử trong cùng một ngữ cảnh. Dạng đó có bao nhiêu công thức chính quy?
2. Suy dẫn ngược $\exists y \, \varphi \vdash_{\vec{x}} \exists y \, \varphi$ bằng quy tắc 5, và cho biết nó cho dãy suy diễn nào trong ngữ cảnh $\vec{x}, y$.
:::
