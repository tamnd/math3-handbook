---
title: Các sợi trên mặt phẳng
source: content/F14-monoidal-categories/06-rigid-categories/07-rgpv-temperley-lieb.md
source_hash: "00d8259d"
translator: agent
reviewed_by: ""
---

Còn lại gì nếu ta giữ các sợi uốn cong và quên đi các hộp? Lấy một vật là vật đối ngẫu của chính nó, và mọi hình gồm các sợi của nó mà không có chỗ giao cắt nào và không có hộp nào. Một vòng khép kín là một vô hướng $\delta$. Các hình này lập thành một đại số có một trình bày ngắn, và với một $\delta$ thích hợp, chúng chứa các bện.

## Các cặp ghép hợp thành được

::: definition def:rgpv-temperley-lieb (Phạm trù Temperley-Lieb)
Cho $K$ là một trường và $\delta \in K$. Một *cặp ghép phẳng* từ $m$ đến $n$ có $m$ điểm trên cạnh trên của một hình chữ nhật và $n$ điểm trên cạnh dưới. Các đường cong rời nhau bên trong hình chữ nhật nối các điểm thành từng cặp. Hai hình như vậy là cùng một cặp ghép nếu chúng nối cùng các cặp điểm.

Trong **phạm trù Temperley-Lieb** $\mathsf{TL}(\delta)$, các vật là các số $0, 1, 2, \dots$, và $\operatorname{Hom}(m, n)$ là không gian vectơ nhận các cặp ghép phẳng từ $m$ đến $n$ làm cơ sở. Để có $b \circ a$, ta đặt $a$ ở trên $b$ và nối các sợi. Nếu xuất hiện $c$ đường tròn khép kín thì ta bỏ chúng đi và nhân với $\delta^c$. Tích tensor là $m \otimes n = m + n$, với các hình đặt cạnh nhau. *Đại số Temperley-Lieb* là $\mathrm{TL}_n(\delta) = \operatorname{End}(n)$.
:::

Phép hợp thành có tính kết hợp, vì cả hai cách đặt dấu ngoặc đều là cùng một chồng gồm ba hình, với cùng các đường tròn. Vậy $\mathsf{TL}(\delta)$ là một phạm trù monoidal tuyến tính ngặt với $\operatorname{End}(0) = K$. Số $1$ là vật đối ngẫu trái của chính nó, trong đó $\operatorname{ev}$ và $\operatorname{coev}$ là hai chỗ quay. Theo phần 3 của @prop:rgpv-mates, mỗi số là vật đối ngẫu của chính nó, với các chỗ quay lồng nhau. Đối tác của một cặp ghép là cặp ghép đó được quay nửa vòng. Sau hai lần quay nửa vòng, $f^{**} = f$, nên các cấu xạ đồng nhất là một cấu trúc pivotal. Với cả hai vết của một cặp ghép, ta nối mỗi điểm trên với điểm dưới có cùng số thứ tự. Vậy cả hai có cùng các đường tròn, và $\mathsf{TL}(\delta)$ là một phạm trù cầu với $\dim n = \delta^n$.

Với $1 \leq i \leq n - 1$, gọi $e_i$ là cặp ghép nối hai điểm trên thứ $i$ và thứ $i + 1$, nối hai điểm dưới thứ $i$ và thứ $i + 1$, và đưa mỗi điểm khác thẳng xuống dưới. Trong tích $a b = a \circ b$, hình của $b$ nằm ở trên.

::: example ex:rgpv-tl-products (Hai tích)
Trong $\mathrm{TL}_4(\delta)$, sợi trong $e_1 e_2 e_1$ đi từ cung trên đến cung dưới của $e_1$ là một đường zigzag. Ta kéo thẳng nó và được $e_1 e_2 e_1 = e_1$. Trong $e_1 e_3$, các cung ở những chỗ khác nhau, nên $e_1 e_3 = e_3 e_1$, với hai cung ở trên và hai cung ở dưới. Trong $e_1 e_1$, cung dưới của một nhân tử và cung trên của nhân tử kia tạo thành một đường tròn, nên $e_1^2 = \delta e_1$. @fig:rgpv-matchings cho thấy mọi cặp ghép từ $4$ đến $4$.
:::

::: figure fig:rgpv-matchings {fig=f14-rgpv-matchings width=0.95}
Tất cả $14$ cặp ghép phẳng từ $4$ đến $4$, mỗi cặp ghép đi cùng từ dạng chuẩn của nó trong chứng minh của @thm:rgpv-temperley-lieb. Các dấu ngoặc cho thấy các khối của một từ có nhiều hơn một khối. Chữ cuối là chữ ở cao nhất trong hình.
:::

## Phần tử sinh và quan hệ

Ba quy tắc của ví dụ trên có cho mọi quan hệ không?

::: theorem thm:rgpv-temperley-lieb (Trình bày của đại số Temperley-Lieb)
Cho $n \geq 1$ và cho $A_n$ là $K$-đại số có các phần tử sinh $e_1, \dots, e_{n-1}$ và các quan hệ
$$ e_i^2 = \delta e_i , \qquad e_i e_j e_i = e_i \ \text{ với } \lvert i - j \rvert = 1 , \qquad e_i e_j = e_j e_i \ \text{ với } \lvert i - j \rvert \geq 2 . $$ {#eq:rgpv-tl-relations}
Khi đó $A_n \to \mathrm{TL}_n(\delta)$ với $e_i \mapsto e_i$ là một đẳng cấu. Số chiều của cả hai đại số là số Catalan $C_n$.
:::

::: proof
Kế hoạch như sau. Ta đếm các cặp ghép, ta chứng minh rằng ánh xạ này là toàn ánh, và ta chứng minh rằng có $C_n$ từ sinh ra không gian vectơ $A_n$. Các quan hệ đúng trong $\mathrm{TL}_n(\delta)$ như trong @ex:rgpv-tl-products, nên có một ánh xạ như vậy.

*Số các cặp ghép.* Hãy đi một vòng quanh hình chữ nhật. Một cặp ghép phẳng từ $n$ đến $n$ là một cách nối $2n$ điểm trên một đường tròn bằng các đường cong rời nhau. Gọi $m_n$ là số các cách nối đó, với $m_0 = 1$. Điểm thứ nhất được nối với điểm thứ $2k + 2$ với một $k$ nào đó, vì các điểm nằm giữa chúng được nối thành từng cặp. Có $k$ cặp ở một phía của đường cong này và $n - 1 - k$ cặp ở phía kia. Vậy $m_n = \sum_{k=0}^{n-1} m_k m_{n-1-k}$, và $m_n = C_n$ theo @eq:gf-catalan-rule.

*Ánh xạ này là toàn ánh.* Ta chứng minh bằng quy nạp theo $n$ rằng mỗi cặp ghép $d$ từ $n$ đến $n$ là một tích của các $e_i$. Nếu không có hai điểm trên nào được nối với nhau thì mọi sợi đều đi xuống. Chúng không cắt nhau, nên $d = 1$. Nếu có, hãy lấy hai điểm trên được nối với nhau có khoảng cách nhỏ nhất. Các điểm nằm giữa chúng chỉ được nối với nhau, nên không có điểm nào như vậy, và hai điểm đó là điểm thứ $j$ và điểm thứ $j + 1$. Đặt
$$ b_j = e_{n-1} e_{n-2} \cdots e_j . $$
Cặp ghép này nối hai điểm trên thứ $j$ và thứ $j + 1$, và nối hai điểm dưới thứ $n - 1$ và thứ $n$. Các điểm trên khác đi đến các điểm dưới $1, \dots, n - 2$ và giữ nguyên thứ tự của chúng.

Bỏ cung của $j$ và $j + 1$ khỏi $d$, và uốn sợi ở điểm dưới thứ $n$ lên ở phía bên phải. Ta được một cặp ghép $d_0$ từ $n - 1$ đến $n - 1$, có điểm trên cuối cùng là điểm dưới thứ $n$ cũ. Khi đó $d = (d_0 \otimes 1) \circ b_j$, vì cung dưới của $b_j$ lại uốn sợi này xuống. Không có đường tròn nào xuất hiện. Theo giả thiết quy nạp, $d_0$ là một tích của $e_1, \dots, e_{n-2}$.

*Các từ trong $A_n$.* Gọi $A'$ là đại số con của $A_n$ sinh bởi $1, e_1, \dots, e_{n-2}$, và gọi $b_j \in A_n$ là từ ở trên. Ta khẳng định rằng $S = A' + \sum_{j=1}^{n-1} A' b_j$ là toàn bộ $A_n$. Vì $1 \in S$, ta chỉ cần chứng minh $S e_i \subseteq S$ với mỗi $i$. Đối với $A' e_i$ điều này đúng, vì $e_{n-1} = b_{n-1}$. Đối với $b_j e_i$, các quan hệ cho
$$ b_j e_i = \begin{cases} e_i \, b_j & i \leq j - 2 , \\ b_{j-1} & i = j - 1 , \\ \delta \, b_j & i = j , \\ b_{j+1} & i = j + 1 , \\ (e_{i-2} \cdots e_j) \, b_i & i \geq j + 2 . \end{cases} $$
Trong dòng cuối, $e_i$ dời sang trái đến $e_{i-1}$, và $e_i e_{i-1} e_i = e_i$. Sau đó các chữ $e_{i-2}, \dots, e_j$ giao hoán với mọi chữ của $b_i$. Trong mỗi dòng, các chữ đứng trước $b$ thuộc $A'$.

*Từ dạng chuẩn.* Một *khối* là một từ $e_i e_{i-1} \cdots e_j$ với $j \leq i$, trong đó mỗi chỉ số nhỏ hơn chỉ số đứng ngay trước nó một đơn vị. Một *từ dạng chuẩn* là một tích các khối
$$ (e_{i_1} e_{i_1 - 1} \cdots e_{j_1}) (e_{i_2} e_{i_2 - 1} \cdots e_{j_2}) \cdots (e_{i_r} e_{i_r - 1} \cdots e_{j_r}) $$ {#eq:rgpv-normal}
với $i_1 < i_2 < \dots < i_r$ và $j_1 < j_2 < \dots < j_r$. Từ rỗng là một từ dạng chuẩn. Ta chứng minh bằng quy nạp theo $n$ rằng các từ dạng chuẩn sinh ra không gian vectơ $A_n$. Theo giả thiết quy nạp, các từ dạng chuẩn viết bằng các chữ $e_1, \dots, e_{n-2}$ sinh ra không gian vectơ $A'$. Ta chứng minh bằng quy nạp lùi theo $j$ rằng $A' b_j$ nằm trong không gian sinh bởi các từ dạng chuẩn. Cho $v$ là một từ dạng chuẩn trong $A'$ có chữ cuối $e_q$. Nếu $v$ rỗng hoặc $q < j$ thì $v b_j$ là một từ dạng chuẩn. Trường hợp $j = n - 1$ cũng nằm ở đây. Nếu $q \geq j$ thì
$$ e_q b_j = (e_{n-1} \cdots e_{q+2}) (e_q e_{q+1} e_q) (e_{q-1} \cdots e_j) = (e_q \cdots e_j) (e_{n-1} \cdots e_{q+2}) . $$
Vậy $v b_j$ thuộc $A' b_{q+2}$, hoặc thuộc $A'$ nếu $q = n - 2$. Vì $q + 2 > j$ nên cả hai đều nằm trong không gian sinh đó.

*Phép đếm.* Cho ứng với từ @eq:rgpv-normal đường đi
$$ U^{i_1} D^{j_1} \, U^{i_2 - i_1} D^{j_2 - j_1} \cdots U^{n - i_r} D^{n - j_r} $$
gồm các bước $U$ đi lên và các bước $D$ đi xuống. Sau khối thứ $k$, độ cao của nó là $i_k - j_k \geq 0$, nên nó là một đường Dyck có $2n$ bước. Vị trí các đỉnh của nó cho lại các số $i_k$ và $j_k$, và mỗi đường Dyck đều có dạng này. Theo @prop:gf-dyck-count, có $C_n$ đường như vậy. Vậy $\dim A_n \leq C_n$. Toàn ánh đến $\mathrm{TL}_n(\delta)$, một đại số có số chiều $C_n$, là một đẳng cấu, và các từ dạng chuẩn là một cơ sở.
:::

Với $n = 1, \dots, 5$, các số chiều là $1, 2, 5, 14, 42$. Với $n = 3$, các từ dạng chuẩn là $1$, $e_1$, $e_2$, $e_1 e_2$ và $e_2 e_1$. Chúng ứng với các đường đi $UUUDDD$, $UDUUDD$, $UUDDUD$, $UDUDUD$ và $UUDUDD$.

## Chỗ giao cắt từ các cặp ghép

Một chỗ giao cắt của hai sợi thì không phẳng. Một tổng của các cặp ghép phẳng có thể đóng vai trò của nó không? Với hai sợi, chỉ có $1$ và $e_1$, nên ta thử $A + A^{-1} e_i$ (@fig:rgpv-bracket).

::: figure fig:rgpv-bracket {fig=f14-rgpv-bracket width=0.8}
Một chỗ giao cắt dưới dạng một tổng của hai cặp ghép phẳng từ $2$ đến $2$. Cặp ghép thứ nhất có hệ số $A$ và cặp ghép thứ hai có hệ số $A^{-1}$.
:::

::: proposition prop:rgpv-bracket (Các bện từ các cặp ghép)
Cho $A \in K^\times$ và $n \geq 2$, và đặt $s_i = A + A^{-1} e_i$ trong $\mathrm{TL}_n(\delta)$.

1. Nếu $\delta = -A^2 - A^{-2}$ thì $s_i$ là khả nghịch với $s_i^{-1} = A^{-1} + A e_i$, và các $s_i$ thỏa các quan hệ bện @eq:brcr-braid-relations. Vậy chúng cho một đồng cấu từ $B_n$ đến nhóm các phần tử khả nghịch của $\mathrm{TL}_n(\delta)$.
2. Nếu $n \geq 3$ và $s_1 s_2 s_1 = s_2 s_1 s_2$ thì $\delta = -A^2 - A^{-2}$.
:::

::: proof
Ta có $(A + A^{-1} e_i)(A^{-1} + A e_i) = 1 + (A^2 + A^{-2} + \delta) \, e_i$, và hai nhân tử này giao hoán với nhau. Với $\delta$ của phần 1, tích này là $1$. Nếu $\lvert i - j \rvert \geq 2$ thì $e_i$ và $e_j$ giao hoán với nhau, và $s_i$ và $s_j$ cũng vậy. Theo @eq:rgpv-tl-relations, ta có
$$ s_1 s_2 s_1 = A^3 + A (2 e_1 + e_2) + A^{-1} (e_1 e_2 + e_2 e_1 + \delta e_1) + A^{-3} e_1 . $$
Ta đổi chỗ $1$ và $2$ để có tích kia. Hiệu của hai tích là
$$ s_1 s_2 s_1 - s_2 s_1 s_2 = A^{-1} (A^2 + A^{-2} + \delta) (e_1 - e_2) . $$ {#eq:rgpv-braid-defect}
Phép tính này cũng đúng cho $i$ và $i + 1$. Từ đó suy ra phần 1. Đối với phần 2, $e_1$ và $e_2$ là hai phần tử khác nhau của cơ sở, nên thừa số $A^2 + A^{-2} + \delta$ bằng $0$.
:::

::: example ex:rgpv-tl-two (Hai sợi)
Cho $\delta = -A^2 - A^{-2}$ trong $\mathrm{TL}_2(\delta)$. Khi đó
$$ s_1^2 = A^2 + (2 + A^{-2} \delta) \, e_1 = A^2 + (1 - A^{-4}) \, e_1 . $$
Phần tử này là một bội của $1$ chỉ khi $A^4 = 1$. Vậy với các $A$ khác, vòng xoắn đầy đủ trên hai sợi không phải là một vô hướng. Với $A = 1.3$ và $\delta = 2$, thừa số trong @eq:rgpv-braid-defect khác $0$, và quan hệ bện không đúng.
:::

Một chương trình lưu một cặp ghép dưới dạng danh sách các điểm được ghép với từng điểm của nó. Đối với tích của $a$ và $b$, với $b$ ở trên, chương trình dán các điểm dưới của $b$ vào các điểm trên của $a$. Hàm ở bên trong sau đây đi theo một sợi từ một điểm ở ngoài đến đầu kia của nó. Hàm này đánh dấu các điểm ở giữa mà nó gặp.

```go file=examples/F14/matchings/matchings.go region=mul
// follow starts at an outer point and returns the other end of its strand.
follow := func(p int, above bool) int {
    for {
        if above {
            if p = b.Pair[p]; p < b.Up {
                return p
            }
            p -= b.Up // now a middle point
        } else {
            if p = a.Pair[p]; p >= mid {
                return b.Up + p - mid
            }
        }
        seen[p] = true
        if above = !above; above {
            p += b.Up
        }
    }
}
```

Mỗi đường tròn chỉ dùng các điểm ở giữa chưa được đánh dấu, nên chương trình tìm các đường tròn từ các điểm đó.

::: check chk:rgpv-temperley-lieb
1. Hãy tính $e_2 e_1 e_3 e_2 e_2$ trong $\mathrm{TL}_4(\delta)$. Từ $e_2 e_1 e_3 e_2$ có phải là một từ dạng chuẩn không, và các khối của nó là gì?
2. Có bao nhiêu cặp ghép phẳng từ $1$ đến $5$?
3. Vết của $e_1$ trong $\mathrm{TL}_2(\delta)$ là gì?
:::
