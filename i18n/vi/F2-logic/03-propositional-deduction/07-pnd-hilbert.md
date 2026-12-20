---
title: Các hệ chứng minh khác
source: content/F2-logic/03-propositional-deduction/07-pnd-hilbert.md
source_hash: "58757dca"
translator: agent
reviewed_by: ""
---

Suy diễn tự nhiên có nhiều quy tắc và một tiên đề, giả thiết. Kiểu hệ chứng minh cũ hơn có nhiều tiên đề và một quy tắc. *Begriffsschrift* năm 1879 của G. Frege suy dẫn các công thức từ một danh sách tiên đề bằng modus ponens [@frege1879], và các hệ loại này được đặt theo tên D. Hilbert. Mục này đưa ra một hệ nhỏ như vậy, chứng minh định lý suy diễn của nó, và chỉ ra rằng nó suy dẫn ra đúng các công thức mà suy diễn tự nhiên suy dẫn ra.

## Một hệ Hilbert

::: definition def:pnd-hilbert-system (Hệ Hilbert)
Trong mục này các công thức được dựng từ các biến và $\bot$ chỉ bằng $\to$, và $\neg \varphi$ thay cho $\varphi \to \bot$. Các tiên đề là mọi thể hiện của ba lược đồ
$$ \begin{aligned} &\mathrm{H1} \quad \varphi \to (\psi \to \varphi) \\ &\mathrm{H2} \quad (\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi)) \\ &\mathrm{H3} \quad \neg \neg \varphi \to \varphi \end{aligned} $$
và quy tắc duy nhất là modus ponens: từ $\varphi \to \psi$ và $\varphi$, suy ra $\psi$. Một phép suy dẫn Hilbert từ một tập $\Gamma$ là một danh sách hữu hạn các công thức $\varphi_1, \dots, \varphi_m$. Mỗi $\varphi_i$ trong đó là một phần tử của $\Gamma$, một tiên đề, hoặc suy ra bằng modus ponens từ $\varphi_j$ và $\varphi_k$ với $j, k < i$. Ở đây modus ponens có nghĩa là $\varphi_j = \varphi_k \to \varphi_i$. Ta viết $\Gamma \vdash_{\mathrm{H}} \varphi$ nếu có một phép suy dẫn Hilbert nào đó từ $\Gamma$ kết thúc bằng $\varphi$. Đây là một **hệ Hilbert**.
:::

::: lean def:pnd-hilbert-system
:::

Một phép suy dẫn Hilbert là một danh sách, không phải một cây, và không có gì bị rút bỏ. Một dòng có thể được dùng nhiều lần mà không cần sao chép. Cái giá phải trả là các phép suy dẫn khó tìm, ngay cả với các công thức nhỏ.

::: example ex:pnd-hilbert-identity (Phép đồng nhất)
$\vdash_{\mathrm{H}} \varphi \to \varphi$, bằng năm dòng của @fig:pnd-hilbert. Dòng 1 là H2 với $\psi = \varphi \to \varphi$ và $\chi = \varphi$. Dòng 2 là H1 với $\psi = \varphi \to \varphi$. Modus ponens cho dòng 3, dòng 4 là H1 với $\psi = \varphi$, và modus ponens cho dòng 5. Trong suy diễn tự nhiên, cùng công thức đó chỉ cần một bước.
:::

::: figure fig:pnd-hilbert {fig=f2-pnd-hilbert width=0.95}
Công thức $\varphi \to \varphi$ trong hệ Hilbert (bên trái), với năm dòng cùng lý do của chúng, và trong suy diễn tự nhiên (bên phải), với một bước ${\to}\mathrm{I}$. Chương trình của hình kiểm tra mỗi dòng tiên đề với lược đồ của nó và mỗi dòng modus ponens với hai dòng mà nó dẫn ra.
:::

## Định lý suy diễn

Quy tắc ${\to}\mathrm{I}$ biến một phép suy dẫn từ giả thiết $\varphi$ thành một phép suy dẫn của $\varphi \to \psi$. Hệ Hilbert không có quy tắc như vậy, nhưng nó đạt được cùng hiệu quả nhờ một định lý về mọi phép suy dẫn của nó, **định lý suy diễn**.

::: theorem thm:pnd-deduction (Định lý suy diễn)
Với mỗi tập công thức $\Gamma$ và mọi công thức $\varphi$ và $\psi$: $\Gamma \cup \{\varphi\} \vdash_{\mathrm{H}} \psi$ khi và chỉ khi $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi$.
:::

::: proof
Nếu $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi$, hãy thêm các dòng $\varphi$ và $\psi$ vào một phép suy dẫn của $\varphi \to \psi$; dòng thứ hai suy ra bằng modus ponens. Điều này cho $\Gamma \cup \{\varphi\} \vdash_{\mathrm{H}} \psi$.

Ngược lại, cho $\psi_1, \dots, \psi_m$ là một phép suy dẫn Hilbert từ $\Gamma \cup \{\varphi\}$. Ta chứng minh bằng quy nạp mạnh theo $i$ rằng $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi_i$ với mỗi $i$. Có ba trường hợp.

1. $\psi_i = \varphi$. Khi đó $\varphi \to \psi_i$ là $\varphi \to \varphi$, mà @ex:pnd-hilbert-identity suy dẫn ra không cần giả thiết nào.
2. $\psi_i$ là một tiên đề hoặc một phần tử của $\Gamma$. Ba dòng $\psi_i$, rồi $\psi_i \to (\varphi \to \psi_i)$ theo H1, rồi $\varphi \to \psi_i$ bằng modus ponens, suy dẫn $\varphi \to \psi_i$ từ $\Gamma$.
3. $\psi_i$ suy ra từ $\psi_j = \psi_k \to \psi_i$ và $\psi_k$ với $j, k < i$. Theo giả thiết quy nạp, $\Gamma \vdash_{\mathrm{H}} \varphi \to (\psi_k \to \psi_i)$ và $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi_k$. Hãy viết hai phép suy dẫn này nối tiếp nhau, và thêm thể hiện $(\varphi \to (\psi_k \to \psi_i)) \to ((\varphi \to \psi_k) \to (\varphi \to \psi_i))$ của H2 cùng hai bước modus ponens. Dòng cuối là $\varphi \to \psi_i$.

Với $i = m$ điều này cho $\Gamma \vdash_{\mathrm{H}} \varphi \to \psi$.
:::

::: lean thm:pnd-deduction
:::

Chứng minh là một thuật toán: nó biến một phép suy dẫn $m$ dòng từ $\Gamma \cup \{\varphi\}$ thành một phép suy dẫn của $\varphi \to \psi$ từ $\Gamma$, và hàm `Deduce` của examples/F2/nd thực hiện nó. Các trường hợp 2 và 3 thêm ba dòng cho mỗi dòng, và trường hợp 1 thêm năm dòng một lần, nên kết quả có nhiều nhất $3m + 2$ dòng (@exr:pnd-deduce-bound). Định lý suy diễn là lý do H1 và H2 là các tiên đề: trường hợp 2 cần H1, trường hợp 3 cần H2, và trường hợp 1 cần cả hai.

## Hai hệ khớp nhau

Ta so sánh hệ Hilbert với phần của suy diễn tự nhiên có cùng các công thức. Một phép suy dẫn trong đó mỗi công thức được dựng từ các biến và $\bot$ bằng $\to$ chỉ có thể dùng các quy tắc ${\to}\mathrm{I}$, ${\to}\mathrm{E}$, ${\bot}\mathrm{E}$ và RAA. Theo một chiều, phép chuyển là một thuật toán.

::: algorithm alg:pnd-hilbert-to-nd (Từ một phép suy dẫn Hilbert tới một cây)
Đầu vào: một phép suy dẫn Hilbert $\varphi_1, \dots, \varphi_m$ từ $\Gamma$, cùng lý do của mỗi dòng. Đầu ra: một cây $T_i$ cho mỗi dòng.

1. với $i = 1, \dots, m$:
2. nếu $\varphi_i \in \Gamma$: cho $T_i$ là lá $\varphi_i$ với nhãn $0$
3. nếu $\varphi_i$ là một tiên đề: cho $T_i$ là phép suy dẫn của @ex:pnd-h1, @ex:pnd-h2 hoặc @prop:pnd-double-negation cho nó
4. nếu $\varphi_i$ suy ra từ $\varphi_j = \varphi_k \to \varphi_i$ và $\varphi_k$: cho $T_i$ là ${\to}\mathrm{E}$ với các tiền đề $T_j$ và $T_k$
5. trả về $T_m$
:::

Chương trình đi theo thuật toán từng dòng một. Hàm `axiomND` dựng ba phép suy dẫn của bước 3.

```go file=examples/F2/nd/hilbert.go region=hilbert-to-nd
nd := make([]*Derivation, len(lines))
for i, l := range lines {
    switch l.Why {
    case "hyp":
        nd[i] = &Derivation{Rule: "hyp", Labels: []int{0}, Concl: l.F}
    case "mp":
        nd[i] = &Derivation{Rule: "impE", Concl: l.F, Sub: []*Derivation{nd[l.From[0]], nd[l.From[1]]}}
    default:
        nd[i] = axiomND(Norm(l.F), l.Why)
    }
}
return nd[len(nd)-1]
```

::: theorem thm:pnd-hilbert-equivalent (Hai hệ khớp nhau)
Cho $\Gamma$ và $\varphi$ được dựng từ các biến và $\bot$ bằng $\to$. Khi đó $\Gamma \vdash_{\mathrm{H}} \varphi$ khi và chỉ khi có một phép suy dẫn của $\varphi$ trong suy diễn tự nhiên, với mọi công thức của nó được dựng theo cùng cách, mà các giả thiết mở có công thức nằm trong $\Gamma$.
:::

::: proof
Cho $\varphi_1, \dots, \varphi_m$ là một phép suy dẫn Hilbert từ $\Gamma$. Ta chứng minh bằng quy nạp mạnh theo $i$ rằng cây $T_i$ của @alg:pnd-hilbert-to-nd là một phép suy dẫn của $\varphi_i$ mà các giả thiết mở là các cặp $(\gamma, 0)$ với $\gamma \in \Gamma$. Với một phần tử của $\Gamma$ điều này là rõ ràng. Với một tiên đề, $T_i$ là một phép suy dẫn không có giả thiết mở. Với modus ponens, $T_j$ và $T_k$ là các phép suy dẫn theo giả thiết quy nạp, ${\to}\mathrm{E}$ không rút bỏ gì, và các giả thiết mở của $T_i$ là các giả thiết mở của $T_j$ và $T_k$. Các công thức của $T_i$ được dựng từ các công thức của các tiên đề và của $\Gamma$, nên từ các biến và $\bot$ bằng $\to$.

Ngược lại, ta chứng minh bằng quy nạp trên phép suy dẫn (@lem:pnd-induction-derivations) rằng với mỗi phép suy dẫn $D$ như vậy của $\psi$, và mỗi tập $\Delta$ chứa các công thức của các giả thiết mở của $D$, ta có $\Delta \vdash_{\mathrm{H}} \psi$.

1. $D$ là một lá $\psi$. Khi đó $\psi \in \Delta$, và dòng duy nhất $\psi$ là một phép suy dẫn Hilbert.
2. $D$ kết thúc bằng ${\to}\mathrm{E}$ từ $\alpha \to \psi$ và $\alpha$. Các giả thiết mở của cả hai tiền đề nằm trong $\Delta$, nên $\Delta \vdash_{\mathrm{H}} \alpha \to \psi$ và $\Delta \vdash_{\mathrm{H}} \alpha$, và modus ponens cho $\psi$.
3. $D$ kết thúc bằng ${\to}\mathrm{I}^n$, $\psi = \alpha \to \beta$. Các giả thiết mở của tiền đề nằm trong $\Delta \cup \{\alpha\}$, vì chỉ các cặp $(\alpha, n)$ bị rút bỏ. Vậy $\Delta \cup \{\alpha\} \vdash_{\mathrm{H}} \beta$, và @thm:pnd-deduction cho $\Delta \vdash_{\mathrm{H}} \alpha \to \beta$.
4. $D$ kết thúc bằng ${\bot}\mathrm{E}$. Khi đó $\Delta \vdash_{\mathrm{H}} \bot$. Hãy thêm thể hiện $\bot \to (\neg \psi \to \bot)$ của H1, tức là $\bot \to \neg \neg \psi$; modus ponens cho $\neg \neg \psi$, và H3 cùng modus ponens cho $\psi$.
5. $D$ kết thúc bằng $\mathrm{RAA}^n$. Như trong trường hợp 3, $\Delta \cup \{\neg \psi\} \vdash_{\mathrm{H}} \bot$, nên $\Delta \vdash_{\mathrm{H}} \neg \psi \to \bot$, tức là $\neg \neg \psi$. Khi đó H3 và modus ponens cho $\psi$.

Với $\Delta = \Gamma$ và $D$ là một phép suy dẫn của $\varphi$, điều này cho $\Gamma \vdash_{\mathrm{H}} \varphi$.
:::

::: lean thm:pnd-hilbert-equivalent
:::

Phép chuyển của @alg:pnd-hilbert-to-nd có thể làm cho cây lớn hơn nhiều so với danh sách các dòng, vì một dòng được dùng hai lần thì bị sao chép hai lần. Chiều ngược lại, qua định lý suy diễn, cũng có thể làm cho danh sách dài hơn: mỗi lần dùng ${\to}\mathrm{I}$ làm nó dài gấp ba. @exr:pnd-hilbert-all mở rộng hệ Hilbert cho $\wedge$ và $\vee$ bằng thêm tiên đề.

## Sequent

Trong cùng công trình với suy diễn tự nhiên, G. Gentzen đưa ra dạng thứ ba của hệ chứng minh, phép tính sequent [@gentzen1935]. Một sequent $\Gamma \Rightarrow \Delta$ là một cặp danh sách hữu hạn các công thức, được đọc là “nếu mọi công thức của $\Gamma$ đúng thì một công thức nào đó của $\Delta$ đúng”. Các quy tắc của nó tác động lên cả hai vế: mỗi phép nối có một quy tắc đưa nó vào ở vế trái và một quy tắc đưa nó vào ở vế phải, và không quy tắc nào gỡ bỏ một phép nối. Có một quy tắc, phép cắt, thực sự gỡ bỏ một công thức: từ $\Gamma \Rightarrow \Delta, \varphi$ và $\varphi, \Gamma \Rightarrow \Delta$ nó cho $\Gamma \Rightarrow \Delta$, như @prop:pnd-cut làm cho suy diễn tự nhiên. Gentzen chứng minh rằng mỗi phép suy dẫn có thể được viết lại mà không dùng phép cắt. Khi đó mỗi công thức trong một phép suy dẫn là một công thức con của một công thức của kết luận, điều này làm cho việc tìm phép suy dẫn trở thành hữu hạn trong logic mệnh đề. F13 quay lại với định lý này.

::: check chk:pnd-hilbert
1. Công thức $(p \to q) \to (r \to (p \to q))$ khớp với lược đồ nào?
2. Hãy dùng @thm:pnd-deduction để chỉ ra $\varphi \to \psi, \psi \to \chi \vdash_{\mathrm{H}} \varphi \to \chi$.
3. Theo @thm:pnd-hilbert-equivalent và @sec:pnd-classical, $\neg \neg p \to p$ có suy dẫn được trong hệ Hilbert không có H3 không?
:::
