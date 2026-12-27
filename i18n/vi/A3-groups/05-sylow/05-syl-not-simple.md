---
title: Không có nhóm đơn nào có cấp này
source: content/A3-groups/05-sylow/05-syl-not-simple.md
source_hash: "294131ec"
translator: agent
reviewed_by: ""
---

Một nhóm khác $\{e\}$ là đơn khi các nhóm con chuẩn tắc duy nhất của nó là $\{e\}$ và chính nhóm đó. Chương 6 nghiên cứu các nhóm đơn và chứng minh rằng $A_5$ là một nhóm đơn. Ở đây ta dùng các định lý Sylow để chứng tỏ rằng nhiều cấp không có nhóm đơn nào. Phương pháp là đếm. Nếu $n_p = 1$ với một số nguyên tố $p$ nào đó chia hết $|G|$ thì $p$-nhóm con Sylow là chuẩn tắc theo @cor:syl-normal-iff-unique, và nó không phải là $\{e\}$ cũng không phải là $G$, trừ khi $|G|$ là một lũy thừa của $p$.

Các nhóm có cấp là lũy thừa nguyên tố đã được giải quyết. Một nhóm cấp $p$ là cyclic và đơn. Một nhóm $G$ cấp $p^k$ với $k \geq 2$ không đơn: tâm của nó khác $\{e\}$ (@prop:act-p-group-center), và tâm là chuẩn tắc. Nếu tâm là toàn bộ $G$ thì $G$ là abel, và một nhóm con cấp $p$, tồn tại theo định lý Cauchy, là chuẩn tắc và không phải là $\{e\}$ cũng không phải là $G$.

## Các nhóm cấp pq

::: proposition prop:syl-order-pq-cyclic (Các nhóm cấp pq)
Cho $p < q$ là các số nguyên tố với $p \nmid q - 1$. Mọi nhóm cấp $pq$ đều cyclic.
:::

::: proof
Theo @thm:syl-third, $n_q$ chia hết $p$ và $n_q \equiv 1 \pmod q$. Vì $1 < p < q + 1$, số $p$ không đồng dư với 1 modulo $q$, nên $n_q = 1$. Tương tự, $n_p$ chia hết $q$, và $q \not\equiv 1 \pmod p$ theo giả thiết, nên $n_p = 1$. Gọi $P = \langle x \rangle$ và $Q = \langle y \rangle$ là các nhóm con Sylow, có cấp $p$ và $q$. Cả hai đều chuẩn tắc. Giao của chúng là một nhóm con của cả hai, nên cấp của nó chia hết $p$ và $q$, và $P \cap Q = \{e\}$.

Phần tử $c = xyx^{-1}y^{-1}$ nằm trong $Q$, vì $c = (xyx^{-1}) y^{-1}$ và $Q$ chuẩn tắc. Nó nằm trong $P$, vì $c = x (yx^{-1}y^{-1})$ và $P$ chuẩn tắc. Vậy $c = e$, và $xy = yx$. Khi đó $(xy)^j = x^j y^j$ với mọi $j$. Cấp của $xy$ chia hết $pq$. Nếu $(xy)^p = e$ thì $y^p = x^{-p} = e$, nên $q$ chia hết $p$, điều này sai. Nếu $(xy)^q = e$ thì $x^q = y^{-q} = e$, nên $p$ chia hết $q$, điều này sai. Và $xy \neq e$, vì $x \notin Q$. Vậy $xy$ có cấp $pq$, và $G = \langle xy \rangle$.
:::

::: lean prop:syl-order-pq-cyclic
:::

Vậy mọi nhóm cấp $15 = 3 \cdot 5$, $33 = 3 \cdot 11$ hoặc $35 = 5 \cdot 7$ đều cyclic. Điều kiện $p \nmid q - 1$ là cần thiết. Với $6 = 2 \cdot 3$ ta có $2 \mid 2$, và $S_3$ không cyclic. Với $21 = 3 \cdot 7$ ta có $3 \mid 6$, và Chương 7 dựng một nhóm cấp 21 không abel. Trong mọi nhóm cấp $pq$ với $p < q$, bước đầu của chứng minh vẫn đúng: $n_q = 1$, nên nhóm không đơn.

## Đếm các phần tử

Khi $n_p > 1$ với mọi $p$, việc đếm các phần tử vẫn có thể loại trừ một cấp. Hai nhóm con khác nhau có cùng cấp nguyên tố $p$ chỉ giao nhau tại $e$, vì giao của chúng là một nhóm con có cấp chia hết $p$. Vậy $n_p$ nhóm con cấp $p$ chứa $n_p (p - 1)$ phần tử cấp $p$.

::: proposition prop:syl-not-simple (Không có nhóm đơn nào có các cấp này)
Cho $G$ là một nhóm có cấp $n$ thỏa mãn $1 < n < 60$ và không phải là số nguyên tố. Khi đó $G$ không đơn.
:::

::: proof
Nếu $n$ là một lũy thừa của một số nguyên tố thì $G$ không đơn, như đã chứng tỏ ở trên. Nếu có một số nguyên tố $p$ chia hết $n$ mà @thm:syl-third chỉ cho phép $n_p = 1$ thì $G$ không đơn. Kiểm tra mọi cấp dưới 60, bằng tay hoặc bằng chương trình dưới đây, còn lại sáu cấp: 12, 24, 30, 36, 48 và 56. Ta xét lần lượt từng cấp, và giả sử $G$ đơn, nên $n_p > 1$ với mỗi số nguyên tố $p$ chia hết $n$.

1. $n = 12 = 4 \cdot 3$. Khi đó $n_3 = 4$. Bốn nhóm con cấp 3 chứa $4 \cdot 2 = 8$ phần tử cấp 3. Một 2-nhóm con Sylow có 4 phần tử, không phần tử nào có cấp 3, nên nó gồm 4 phần tử còn lại. Vậy chỉ có một nhóm như vậy, và $n_2 = 1$, mâu thuẫn.
2. $n = 24 = 8 \cdot 3$ hoặc $n = 48 = 16 \cdot 3$. Khi đó $n_2 = 3$. Cho $G$ tác động lên ba 2-nhóm con Sylow của nó bằng phép liên hợp. Điều này cho một đồng cấu $\rho : G \to S_3$. Hạt nhân của nó không phải là $G$, vì tác động là bắc cầu theo @thm:syl-second. Nó không phải là $\{e\}$, vì $|G| > 6 = |S_3|$. Vậy hạt nhân là một nhóm con chuẩn tắc khác $\{e\}$ và $G$.
3. $n = 36 = 4 \cdot 9$. Khi đó $n_3 = 4$, và tác động lên bốn 3-nhóm con Sylow cho một đồng cấu $G \to S_4$. Như trong trường hợp 2, hạt nhân của nó không phải là $G$, và không phải là $\{e\}$, vì $36 > 24$.
4. $n = 30 = 2 \cdot 3 \cdot 5$. Khi đó $n_3 = 10$ và $n_5 = 6$. Điều này cho $10 \cdot 2 = 20$ phần tử cấp 3 và $6 \cdot 4 = 24$ phần tử cấp 5. Nhưng $20 + 24 = 44 > 30$.
5. $n = 56 = 8 \cdot 7$. Khi đó $n_7 = 8$, cho $8 \cdot 6 = 48$ phần tử cấp 7. 8 phần tử còn lại phải tạo thành 2-nhóm con Sylow duy nhất, như trong trường hợp 1, nên $n_2 = 1$.

Mỗi trường hợp đều dẫn tới mâu thuẫn, nên không có nhóm nào có các cấp này là đơn.
:::

Lưới của @fig:syl-count-table cho thấy các cấp tới 60 được phân loại thế nào. Hầu hết các cấp không phải là lũy thừa nguyên tố đều có một $p$ chỉ cho phép $n_p = 1$. Cấp 60 là cấp đầu tiên mà các phép đếm và các lập luận ở trên để ngỏ, và Chương 6 chứng tỏ rằng $A_5$ là đơn.

::: figure fig:syl-count-table {fig=a3-syl-count-table width=0.95}
Các cấp từ 1 tới 60, với bốn sắc độ. Chúng đánh dấu các số nguyên tố, các lũy thừa nguyên tố khác, các cấp mà @thm:syl-third buộc $n_p = 1$ với một $p$ nào đó, và bảy cấp 12, 24, 30, 36, 48, 56 và 60 mà định lý để ngỏ. Chứng minh của @prop:syl-not-simple giải quyết sáu cấp đầu trong các cấp để ngỏ. $A_5$ có cấp 60.
:::

## Một cái sàng cho các cấp

Bước đầu của chứng minh là máy móc, nên một chương trình có thể làm nó cho mọi cấp tới một cận cho trước.

::: algorithm alg:syl-sieve (Các cấp mà định lý thứ ba để ngỏ)
Đầu vào: một cận $B$. Đầu ra: các cấp $n \leq B$ không phải là lũy thừa nguyên tố và sao cho @thm:syl-third cho phép một $n_p > 1$ nào đó với mọi số nguyên tố $p$ chia hết $n$.

1. Với mỗi $n$ từ 2 tới $B$, tìm các số nguyên tố chia hết $n$.
2. Nếu chỉ có một số như vậy thì $n$ là một lũy thừa nguyên tố: bỏ qua nó.
3. Nếu không, với mỗi số nguyên tố $p$ như vậy, tìm các số đếm được phép bằng @alg:syl-admissible. Nếu với một $p$ nào đó số đếm được phép duy nhất là 1 thì bỏ qua $n$.
4. Giữ lại các $n$ còn lại.
:::

```go file=examples/A3/sylow/sylow.go region=sieve
for n := 2; n <= bound; n++ {
    ps := Primes(n)
    if len(ps) == 1 {
        continue // a prime power
    }
    left := true
    for _, p := range ps {
        if len(Admissible(n, p)) == 1 {
            left = false // n_p = 1 is forced
            break
        }
    }
    if left {
        open = append(open, n)
    }
}
```

Dưới 200, cái sàng để lại 22 cấp (@fig:syl-orders-ruled-out), và phép thử kiểm tra danh sách này. Hai trong số đó là cấp của các nhóm đơn: 60, cấp của $A_5$, và 168, cấp của $\mathrm{GL}_3(\mathbb{F}_2)$, nhóm này cũng đơn, dù ta không chứng minh điều đó ở đây. Với 20 cấp còn lại, các lập luận tinh hơn cùng kiểu chứng tỏ rằng không có nhóm nào có cấp đó là đơn. Một số lập luận như vậy có trong phần bài tập.

::: figure fig:syl-orders-ruled-out {fig=a3-syl-orders-ruled-out width=0.95}
Các số từ 0 tới 199 trong bốn hàng, mỗi hàng 50 số. 22 cấp mà @alg:syl-sieve để ngỏ có vạch cao kèm số của chúng. Các cấp 60 và 168 của các nhóm đơn $A_5$ và $\mathrm{GL}_3(\mathbb{F}_2)$ được đánh dấu. Chương trình trong `examples/A3/sylow/` tính danh sách này.
:::

::: check chk:syl-not-simple
1. Vì sao mọi nhóm cấp 77 đều cyclic?
2. Một nhóm cấp 21 có $n_7 = 1$. Nó có đơn không?
3. Trong trường hợp 4 của chứng minh, vì sao một phần tử không thể đồng thời có cấp 3 và cấp 5, để hai số đếm không chồng lên nhau?
4. Cái sàng để ngỏ những cấp nào từ 100 tới 150?
:::
