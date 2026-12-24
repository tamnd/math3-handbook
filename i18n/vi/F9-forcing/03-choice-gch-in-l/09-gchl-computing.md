---
title: "Tính toán"
source: content/F9-forcing/03-choice-gch-in-l/09-gchl-computing.md
source_hash: "44fa221d"
translator: agent
reviewed_by: ""
---

Phần đầu của thứ tự $<_{\mathbf{L}}$ trông như thế nào? Các tầng đầu tiên của $\mathbf{L}$ hữu hạn, nên một chương trình có thể viết thứ tự này ra. Chương trình cũng có thể chỉ ra vì sao việc phỏng đoán của @sec:gchl-diamond không thể thực hiện được trong hữu hạn bước.

## 65536 tập đầu tiên

Với $n$ hữu hạn, ta có $L_n = V_n$ (@prop:cstr-levels). Vậy $L_4$ có 16 phần tử và $L_5$ có $2^{16} = 65536$. Ta biểu diễn một tập bằng mã Ackermann $\#x$ của nó, như trong Mục 1.9. Các mã $0, \dots, 15$ là các phần tử của $L_4$.

Nếu dùng trực tiếp @def:gchl-order, ta sẽ cần mọi mã của các công thức, và hầu hết các mã là những số khổng lồ. Phương pháp này dùng được cho mọi danh sách công thức đủ dài để định nghĩa mọi tập mới. Vậy ta cố định một danh sách ngắn. Cho $E_k$ là công thức
$$ x_0 = x_1 \ \vee \ x_0 = x_2 \ \vee \ \dots \ \vee \ x_0 = x_k , $$ {#eq:gchl-list}
và cho $E_0$ là một công thức sai. *Danh sách ngắn* là $E_0, E_1, E_2, \dots$ Trên một tầng hữu hạn, danh sách này định nghĩa mọi tập con: một tập có $k$ phần tử được định nghĩa bằng $E_k$, với các phần tử của tập làm tham số. Vậy với một tầng có $m$ phần tử, danh sách hữu hạn $E_0, \dots, E_m$ là đủ.

::: algorithm alg:gchl-order (Sắp thứ tự tầng kế tiếp)
Đầu vào: các phần tử của $L_n$ theo thứ tự của chúng, và một danh sách hữu hạn các công thức định nghĩa được mỗi tập con của $L_n$. Đầu ra: các phần tử của $L_{n+1}$ theo thứ tự của chúng.

1. Lúc đầu, cho đầu ra gồm các phần tử của $L_n$ theo thứ tự của chúng.
2. Với mỗi công thức $\varphi$ trong danh sách, theo thứ tự của danh sách:
   1. Với mỗi dãy $a$ các tham số từ $L_n$, theo thứ tự của các dãy, đặt $x = D(L_n, \varphi, a)$. Nếu $x$ chưa có trong đầu ra, thêm $x$ vào cuối đầu ra.
3. Dừng.
:::

Thuật toán đúng: tập $x$ được đưa vào đầu ra tại cặp $(\varphi, a)$ đầu tiên định nghĩa nó. Trong chương trình, `Define` tính $D(L_n, \varphi, a)$ dưới dạng một mã.

```go file=examples/F9/diamond/diamond.go region=next
next := append([]uint64{}, stage...)
seen := map[uint64]bool{}
for _, x := range stage {
    seen[x] = true
}
for _, f := range list {
    sequences(stage, f.Params, f.Sorted, func(a []uint64) {
        if x := Define(stage, f, a); !seen[x] {
            seen[x] = true
            next = append(next, x) // f and a are the first name of x
        }
    })
}
return next
```

Với công thức $E_k$, chương trình chỉ duyệt các dãy tăng ngặt. Tên đầu tiên của một tập có $k$ phần tử là danh sách các phần tử của nó theo thứ tự tăng. Một dãy có lặp lại cho một tập nhỏ hơn, và tập này có một công thức sớm hơn. Vậy với bước từ $L_4$ đến $L_5$, tổng cộng có $2^{16}$ dãy, chứ không phải $16^{16}$ dãy cho một công thức.

::: example ex:gchl-first-sets (16 tập đầu tiên)
Với danh sách ngắn, thứ tự của $L_4$, viết bằng mã, là
$$ 0, 1, 2, 3 \ | \ 4, 8 \ | \ 5, 9, 6, 10, 12 \ | \ 7, 11, 13, 14 \ | \ 15 . $$
Bốn tập đầu là các phần tử của $L_3$. Tiếp theo là các tập mới có một phần tử, rồi các tập mới có hai, ba và bốn phần tử. Tập có mã 9 đứng trước tập có mã 6. Thật vậy, $9 = 1 + 8$ là mã của tập có các phần tử $0$ và $2$, còn $6 = 2 + 4$ là mã của tập có các phần tử $1$ và $\{1\}$. Tham số đầu tiên quyết định, và $0 <_{\mathbf{L}} 1$.

*Một danh sách khác.* Đặt công thức $x_0 \notin x_1$ vào trước danh sách ngắn, và gọi kết quả là *danh sách dài*. Bây giờ phần bù của mỗi tập cũ được định nghĩa bằng công thức đầu tiên. Thứ tự của $L_4$ trở thành
$$ 0, 1 \ | \ 3, 2 \ | \ 15, 14, 12, 13 \ | \ 8, 4, 9, 5, 10, 6, 11, 7 . $$
Ngay trong $L_3$, hai tập $\{1\}$ (mã 2) và $2 = \{0, 1\}$ (mã 3) đã đổi chỗ cho nhau.
:::

Bảng sau cho vị trí của năm tập trong số 65536 tập đầu tiên, nếu ta đếm từ 0:

| Tập | Mã | Vị trí, danh sách ngắn | Vị trí, danh sách dài |
| --- | --- | --- | --- |
| $2$ | 3 | 3 | 2 |
| $3$ | 11 | 12 | 14 |
| $V_3$ | 15 | 15 | 4 |
| $4$ | 2059 | 718 | 724 |
| $V_4$ | 65535 | 65535 | 16 |

Vậy *thứ tự phụ thuộc vào danh sách các công thức*, và phụ thuộc cả vào thứ tự của chúng trong danh sách. Các tầng thì không. Trong cả hai thứ tự, 16 vị trí đầu tiên thuộc về $L_4$. Một định lý về $<_{\mathbf{L}}$ chỉ dùng những gì đúng với mỗi danh sách mà một công thức tuyệt đối định nghĩa: đó là một thứ tự tốt, các tầng là các đoạn đầu, và thứ tự này tuyệt đối.

Ở tầng $\omega$, danh sách ngắn không đủ. Danh sách này chỉ định nghĩa các tập hữu hạn, mà $L_{\omega + 1}$ còn chứa cả tập các số chẵn. Từ đó trở đi, ta cần mọi công thức.

## Một trò chơi phỏng đoán có kết thúc

Ta chơi trò chơi của @sec:gchl-diamond với các số hữu hạn. Có người cho ta xem dần một tập $A \subseteq \{0, \dots, n - 1\}$ từ dưới lên. Tại mỗi chỗ $k = 1, \dots, n$, ta có một phỏng đoán $A_k \subseteq \{0, \dots, k - 1\}$ cho tập $A \cap k$, trong đó $k = \{0, \dots, k - 1\}$. Các phỏng đoán được cố định từ trước. Có thể bắt được mỗi $A$ ít nhất là một lần không?

::: proposition prop:gchl-finite-game (Trong trò chơi hữu hạn có tập thoát được)
Cho $n \ge 1$, và cho $A_k \subseteq k$ với $k = 1, \dots, n$. Khi đó tập
$$ A = \{k - 1 : 1 \le k \le n, \ k - 1 \notin A_k\} $$ {#eq:gchl-diagonal}
thỏa $A \cap k \ne A_k$ với mỗi $k = 1, \dots, n$.
:::

::: proof
Số $k - 1$ thuộc $A$ khi và chỉ khi nó không thuộc $A_k$. Vì $k - 1 < k$, hai tập $A \cap k$ và $A_k$ khác nhau tại $k - 1$.
:::

Đây là lập luận đường chéo của Cantor. Trong chương trình, đó là một vòng lặp:

```go file=examples/F9/diamond/diamond.go region=evader
var a uint64
for k := 1; k < len(guess); k++ {
    if !hfset.In(uint64(k-1), guess[k]) {
        a |= 1 << (k - 1) // k-1 is not in the guess at k, so it goes into A
    }
}
return a
```

Có bao nhiêu tập thoát được? Điều này phụ thuộc vào các phỏng đoán. Nếu tại mỗi $k$, ta phỏng đoán tập các số chẵn nhỏ hơn $k$ thì một tập không bị bắt tại chỗ nào khi và chỉ khi tập đó không chứa $0$, và có $2^{n-1}$ tập như vậy. Với $n = 16$, đó là 32768 tập. Nếu ta phỏng đoán $A_k = \{k - 1\}$ thì $A$ bị bắt tại $k$ khi và chỉ khi $k - 1$ là phần tử nhỏ nhất của $A$. Vậy chỉ có tập rỗng thoát được. Theo mệnh đề, không danh sách nào làm tốt hơn.

Vì sao cùng lập luận đó không bác bỏ $\Diamond$? Tập $A$ thoát khỏi phỏng đoán tại $k$ nhờ câu hỏi “số $k - 1$ có thuộc $A$ không?”, và câu hỏi này chỉ thuộc về $k$. Trên $\omega_1$, có một câu hỏi như vậy cho mỗi số thứ tự kế tiếp $\alpha + 1$: “số $\alpha$ có thuộc $A$ không?” Vậy với mỗi dãy phỏng đoán, có một tập không bị bắt tại số thứ tự kế tiếp nào. Tại một số thứ tự giới hạn $\alpha$, không còn câu hỏi nào. Ta đã biết tập $A \cap \alpha$ khi mọi câu hỏi ở phía dưới $\alpha$ đã được trả lời. Đây là lý do vì sao chứng minh của @thm:gchl-diamond chỉ xét các số thứ tự giới hạn.

Trò chơi hữu hạn cho thấy ý tưởng này và không cho thấy gì hơn. Nó không chứng minh gì về $\Diamond$. Thật ra, trò chơi hữu hạn là như nhau trong mọi mô hình của ZFC, còn $\Diamond$ đúng trong một số mô hình và sai trong một số mô hình khác, nếu ZFC phi mâu thuẫn.

::: check chk:gchl-computing
1. Theo thứ tự của danh sách ngắn, tập nào đứng ngay sau 16 phần tử của $L_4$?
2. Công thức $E_2$ định nghĩa tập nào trên $L_3$ với các tham số $(1, 1)$? Vì sao chương trình không cần dãy này?
3. Tìm tập $A$ của @eq:gchl-diagonal với $n = 4$ và các phỏng đoán $A_k = \{k - 1\}$.
4. Giả sử ta được viết hai phỏng đoán tại mỗi chỗ $k$. Với những $n$ nào ta có thể bắt được mỗi tập?
:::
