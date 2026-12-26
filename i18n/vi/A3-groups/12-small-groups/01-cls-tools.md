---
title: Công cụ và kế hoạch
source: content/A3-groups/12-small-groups/01-cls-tools.md
source_hash: "76177bad"
translator: agent
reviewed_by: ""
---

Hãy so sánh $D_4$ và $Q_8$. Cả hai đều có 8 phần tử, và không nhóm nào là abel. Trong $D_4$ các phép quay $r$ và $r^3$ có cấp 4, còn phép quay nửa vòng $r^2$ và bốn phép phản xạ có cấp 2. Trong $Q_8$ phần tử $-1$ có cấp 2, và sáu phần tử $\pm i$, $\pm j$, $\pm k$ có cấp 4, vì $i^2 = j^2 = k^2 = -1$. Vậy $D_4$ có năm phần tử cấp 2 còn $Q_8$ có một. Một đẳng cấu biến một phần tử cấp 2 thành một phần tử cấp 2, nên $D_4$ và $Q_8$ không đẳng cấu. Số đếm này là bất biến chính của chương.

## Phân bố cấp

::: definition def:cls-order-profile (Phân bố cấp)
Cho $G$ là một nhóm hữu hạn. **Phân bố cấp** của $G$ là hàm biến mỗi số nguyên $d \geq 1$ thành số phần tử cấp $d$ trong $G$. Ta viết nó thành một danh sách các cặp $d{:}c$, mỗi cặp cho một $d$ có $c \neq 0$ phần tử cấp $d$.
:::

::: lean def:cls-order-profile
:::

Như vậy $D_4$ có phân bố $1{:}1 \ 2{:}5 \ 4{:}2$, và $Q_8$ có phân bố $1{:}1 \ 2{:}1 \ 4{:}6$. Trong mọi phân bố, tổng các số đếm bằng $|G|$, số đếm cho $d = 1$ là 1, và mỗi $d$ xuất hiện đều chia hết $|G|$, theo định lý Lagrange (@thm:cos-lagrange).

Theo @prop:grp-isomorphism-invariants, các nhóm đẳng cấu có cùng số phần tử với mỗi cấp. Vậy các nhóm đẳng cấu có cùng [phân bố cấp]{.idx}, và hai nhóm có phân bố khác nhau thì không đẳng cấu. Chiều ngược lại nói chung là sai: @sec:cls-beyond chỉ ra hai nhóm cấp 16 có cùng phân bố. Tới cấp 15 chiều ngược lại là đúng, và @prop:cls-profiles-differ chứng minh điều đó.

Có ba loại nhóm mà bạn viết được ngay phân bố của chúng.

1. *Nhóm cyclic.* Trong $\mathbb{Z}/n$ các phần tử cấp $d$ là các phần tử sinh của nhóm con duy nhất cấp $d$. Vậy với mỗi ước $d$ của $n$ có $\varphi(d)$ phần tử như thế, như chứng minh của @prop:cos-phi-sum cho thấy. Với $n = 8$ phân bố là $1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4$.
2. *Tích.* Cấp của $(a, b)$ trong $A \times B$ là bội chung nhỏ nhất của các cấp của $a$ và $b$. Trong $\mathbb{Z}/4 \times \mathbb{Z}/2$ các phần tử $(2, 0)$, $(0, 1)$ và $(2, 1)$ có cấp 2, và bốn phần tử có thành phần thứ nhất là 1 hoặc 3 có cấp 4. Phân bố là $1{:}1 \ 2{:}3 \ 4{:}4$.
3. *Nhóm nhị diện.* Trong $D_n$ có $n$ phép phản xạ cấp 2, và các phép quay tạo thành một nhóm cyclic cấp $n$. Với $n$ lẻ, phân bố của $D_n$ là phân bố của $\mathbb{Z}/n$ thêm $2{:}n$.

Một chương trình tìm phân bố của một nhóm từ bảng nhân của nó. Nó tính cấp của mỗi phần tử bằng cách nhân lặp lại, rồi đếm.

::: algorithm alg:cls-order-profile (Phân bố cấp)
Đầu vào: bảng nhân của một nhóm hữu hạn $G$, với phần tử đơn vị là phần tử 0. Đầu ra: phân bố cấp của $G$.

1. Với mỗi phần tử $a$, nhân $a$ với chính nó cho tới khi tích bằng phần tử đơn vị. Số thừa số là cấp của $a$.
2. Đếm số phần tử có mỗi cấp.
:::

Gói `smallgroups` làm việc này trong vài dòng.

```go file=examples/A3/smallgroups/smallgroups.go region=profile
prof := map[int]int{}
for a := range t {
    prof[ElementOrder(t, a)]++
}
```

Mỗi cấp cần nhiều nhất $|G|$ phép nhân, nên toàn bộ công việc là nhiều nhất $|G|^2$ phép nhân, vài trăm phép nhân cho các nhóm của chương này.

## Các công cụ

Các chứng minh của chương này dùng những kết quả sau từ các chương trước.

1. *Lagrange.* Cấp của mỗi phần tử chia hết $|G|$ (@thm:cos-lagrange). Một nhóm cấp nguyên tố là cyclic (@cor:cos-prime-order).
2. *Cauchy.* Nếu một số nguyên tố $p$ chia hết $|G|$, thì $G$ có một phần tử cấp $p$ (@thm:act-cauchy).
3. *Sylow.* Nếu $|G| = p^a m$ với $p \nmid m$, thì số $n_p$ các $p$-nhóm con Sylow chia hết $m$ và đồng dư với 1 theo môđun $p$ (@thm:syl-third). Mọi $p$-nhóm con Sylow đều liên hợp (@thm:syl-second), nên $n_p = 1$ đúng khi $p$-nhóm con Sylow là chuẩn tắc.
4. *Chỉ số 2.* Một nhóm con có chỉ số 2 là chuẩn tắc (@prop:hom-index-two) và chứa bình phương của mọi phần tử (@lem:cos-index-two-squares).
5. *Tích nửa trực tiếp.* Nếu $N$ chuẩn tắc trong $G$ và $H$ là một phần bù của $N$, thì $G \cong N \rtimes_\varphi H$, trong đó $\varphi$ là phép liên hợp (@thm:sdp-internal-semidirect). Các phép xoắn sai khác nhau một tự đẳng cấu cho các nhóm đẳng cấu (@prop:sdp-isomorphic-twists).
6. *Nhóm abel.* Nếu $n = p_1^{e_1} \cdots p_r^{e_r}$, thì có $p(e_1) \cdots p(e_r)$ nhóm abel cấp $n$, trong đó $p(e)$ là số các phân hoạch của $e$ (@prop:fab-count-p-power).
7. *Phép trình bày.* Nếu các phần tử của một nhóm thỏa mãn các từ quan hệ của một phép trình bày, thì định lý von Dyck cho một đồng cấu từ nhóm được trình bày (@thm:pres-dyck).

Công cụ thứ sáu giải quyết các nhóm abel. Vì $p(1) = 1$, $p(2) = 2$ và $p(3) = 3$, mỗi cấp tới 15 có một nhóm abel, trừ các cấp 4, 9 và 12 có hai nhóm mỗi cấp và cấp 8 có ba nhóm. Tổng cộng là 20 nhóm abel. Công việc của chương là tìm các nhóm không abel, và chứng minh rằng không có nhóm nào khác.

## Kế hoạch

Ta sắp xếp các cấp tới 15 theo dạng phân tích ra thừa số nguyên tố của chúng:

| dạng | cấp | mục |
| --- | --- | --- |
| $1$ và $p$ | 1, 2, 3, 5, 7, 11, 13 | @sec:cls-prime-squares |
| $p^2$ | 4, 9 | @sec:cls-prime-squares |
| $pq$ | 6, 10, 14, 15 | @sec:cls-pq |
| $p^3$ | 8 | @sec:cls-order-eight |
| $p^2 q$ | 12 | @sec:cls-order-twelve |

Với mỗi cấp, trước hết ta chứng minh rằng mọi nhóm có cấp đó đẳng cấu với một nhóm trong một danh sách ngắn, rồi ta chứng minh rằng các nhóm trong danh sách có phân bố khác nhau. @sec:cls-table gom các kết quả vào một bảng.

::: check chk:cls-tools
1. Tìm phân bố cấp của $\mathbb{Z}/6$ và của $S_3$.
2. Tìm phân bố cấp của $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$.
3. Dùng @prop:fab-count-p-power để đếm các nhóm abel cấp 8 và cấp 12, và liệt kê chúng.
:::
