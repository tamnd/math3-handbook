---
title: "Tính toán"
source: content/A15-finite-group-theory/11-cfsg-classification/09-cfsg-computing.md
source_hash: "09af5472"
translator: agent
reviewed_by: ""
---

Giả sử một máy tính đã tìm ra một nhóm hoán vị đơn và cấp của nó. Đó là nhóm nào? Với định lý phân loại, đây là một phép tìm kiếm trong một danh sách. Với phần lớn các cấp, chỉ có một câu trả lời.

## Cấp của một nhóm đơn

::: theorem thm:cfsg-orders (Các nhóm đơn có cùng cấp) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Cho $S$ và $T$ là hai nhóm đơn hữu hạn không abel với $|S| = |T|$ và không đẳng cấu với nhau. Khi đó, theo định lý phân loại, $S$ và $T$, theo một thứ tự nào đó, là

1. $A_8$ và $\mathrm{PSL}_3(4)$, hoặc
2. $\mathrm{P}\Omega_{2m+1}(q)$ và $\mathrm{PSp}_{2m}(q)$ với một $m \ge 3$ nào đó và một $q$ lẻ nào đó.

Mỗi cặp trong các cặp này gồm hai nhóm có cùng cấp và không đẳng cấu với nhau.
:::

*Định lý này không được chứng minh ở đây*; xem [@kimmerle1990]. Với định lý phân loại, nó là một phát biểu về các công thức của @thm:liet-table. Artin so sánh các cấp của các nhóm tuyến tính vào năm 1955 [@artin1955], khi nhiều họ còn chưa được biết. Không có ba nhóm đơn khác nhau nào có cùng cấp.

Hai nhóm ở phần 2 thuộc các kiểu $B_m$ và $C_m$. Trong bảng, cả hai có cùng một tích và cùng số chia 2. Với $m = 2$, hai nhóm đẳng cấu với nhau, và với $q$ chẵn cũng vậy.

::: example ex:cfsg-smallest-pair (Cặp nhỏ nhất của phần 2)
Cho $m = 3$ và $q = 3$. Cả $\mathrm{P}\Omega_7(3)$ và $\mathrm{PSp}_6(3)$ đều có cấp
$$
\tfrac12 \cdot 3^9 (3^2 - 1)(3^4 - 1)(3^6 - 1) = \tfrac12 \cdot 19683 \cdot 8 \cdot 80 \cdot 728 = 4585351680 .
$$ {#eq:cfsg-smallest-pair}
Các phần tử cấp 2 phân biệt hai nhóm này. Trong $\mathrm{P}\Omega_7(3)$, một phần tử như thế có giá trị riêng $-1$ trên một không gian có số chiều 2, 4 hoặc 6, và cả ba số chiều đều xuất hiện. Vậy có ít nhất ba lớp liên hợp. Trong $\mathrm{PSp}_6(3)$ có hai lớp. Một lớp đến từ các ma trận $g \ne \pm 1$ với $g^2 = 1$, và lớp kia đến từ các ma trận với $g^2 = -1$.
:::

## Từ cấp đến tên

Danh sách là vô hạn, nên phép tìm kiếm cần một cận. Với một kiểu cố định, cấp là một tích các đa thức theo $q$, chia cho một số nhỏ $c$. Tích ấy tăng theo $q$. Vậy với mỗi $c$ có nhiều nhất một $q$, và một phép tìm kiếm bằng cách chia đôi khoảng tìm ra nó. Không cần phân tích số $n$ ra thừa số.

::: algorithm alg:cfsg-recognize (Các tên ứng với một cấp) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: một số tự nhiên $n$. Đầu ra: mọi nhóm đơn hữu hạn không abel có cấp $n$, sai khác một đẳng cấu.

1. So sánh $n$ với $k!/2$ cho $k = 5, 6, \dots$ chừng nào $k!/2 \le n$.
2. Lấy một kiểu của @thm:liet-table với số $m$ của nó, và một giá trị $c$ mà cột cuối có thể có. Cho $F(q)$ là cột thứ ba. Nếu $F(2) > cn$, hãy bỏ qua kiểu này. Nếu không, hãy tìm số nguyên $q$ lớn nhất với $F(q) \le cn$.
3. Kiểm tra xem $F(q) = cn$ có đúng không, $q$ có phải là một lũy thừa của một số nguyên tố không, và $c$ có phải là số đúng với $q$ này không. Ghi nhóm lại nếu tất cả những điều này đều đúng và bảng cho phép $q$ với kiểu này. Bỏ đi các ngoại lệ của định lý và các tên thứ hai của Mục 11.2.
4. Lặp lại các bước 2 và 3 cho mọi kiểu và mọi $c$. Số lần lặp là hữu hạn, vì $F(2)$ tăng nhanh theo $m$ và $c \le m + 1$.
5. So sánh $n$ với các cấp của 26 nhóm sporadic và với 17971200.
:::

Các bước 1 đến 5 tìm ra mọi nhóm cấp $n$ trong danh sách của @thm:cfsg-classification. Việc danh sách có mọi nhóm đơn chính là định lý phân loại. Vậy đầu ra chỉ đầy đủ nếu ta dùng định lý này.

```go file=examples/A15/cfsg/recognize.go region=recognize
    for k, order := int64(5), big.NewInt(60); order.Cmp(n) <= 0; {
        if order.Cmp(n) == 0 {
            names = append(names, fmt.Sprintf("A_%d", k))
        }
        k++
        order = new(big.Int).Mul(order, big.NewInt(k))
    }
    for _, f := range families(n) {
        _, _, values := f.formula()
        for _, c := range values {
            product := new(big.Int).Mul(n, big.NewInt(int64(c)))
            q := largest(product, f.Universal)
            if f.Universal(q).Cmp(product) != 0 || f.Center(q) != c {
                continue
            }
            if p, e := PrimePower(q); e > 0 && f.allowed(q, p, e) {
                names = append(names, f.Name(q))
            }
        }
    }
    for _, s := range append(Sporadic(), Simple{"2F_4(2)'", Tits}) {
        if s.Order.Cmp(n) == 0 {
            names = append(names, s.Name)
        }
    }
```

`TestRecognize` chạy chương trình này cho cấp của mỗi nhóm đơn dưới $10^8$ và của mỗi nhóm sporadic, và nó nhận lại đúng các tên. `TestBelow` đếm các nhóm có cấp nhỏ hơn 1000000. Nó tìm thấy 56 nhóm và 55 cấp, như Mục 11.1 đã nói.

::: example ex:cfsg-25920 (Một nhóm đơn cấp 25920)
Cho $S$ là nhóm đơn với $|S| = 25920 = 2^6 \cdot 3^4 \cdot 5$. Ta tìm bằng tay và dùng các lũy thừa nguyên tố đầy đủ, như trong @ex:cfsg-7920. Không số $k!/2$ nào bằng 25920, vì $8!/2 = 20160$ và $9!/2 = 181440$. Trong bảng, $q^N$ phải là $64$, $81$ hoặc $5$.

- Với $N = 1$, các nhóm $\mathrm{PSL}_2(q)$ với $q = 64, 81, 5$ có các cấp 262080, 265680 và 60.
- Với $N = 2$, chỉ $\mathrm{Sz}(8)$ là có thể, và nó có cấp 29120.
- Với $N = 3$, ta có $q = 4$. Các cấp là 20160 với $\mathrm{PSL}_3(4)$ và 62400 với $\mathrm{PSU}_3(4)$. Kiểu ${}^2G_2$ cần một lũy thừa của 3.
- Với $N = 4$, ta có $q = 3$. Nhóm $\mathrm{PSp}_4(3)$ có cấp $3^4 \cdot 8 \cdot 80/2 = 25920$.
- Với $N = 6$, ta có $q = 2$. Các kiểu là $A_3$, ${}^2A_3$ và $G_2$, và các số theo thứ tự đó là $20160$, $25920$ và $12096$.

Không nhóm sporadic nào có cấp này, và nhóm con hoán tử của các ngoại lệ cũng không. Vậy $S$ là $\mathrm{PSp}_4(3)$ hoặc $\mathrm{PSU}_4(2)$. Theo bảng trong Mục 11.2, đây là hai tên của cùng một nhóm.
:::

## Từ một nhóm hoán vị đến một tên

Cho $G$ được cho bởi các phép hoán vị. Một chuỗi ổn định hóa cho $|G|$ (@alg:alt-schreier-sims), và @alg:cfsg-recognize cho các tên. Nếu chỉ có một tên thì đã xong. Nếu có hai tên, ta cần thêm một tính chất nữa của $G$. Với cấp 20160, các phần tử cấp 15 phân định.

- Một phần tử cấp 15 trong $A_8$ là tích của một chu trình độ dài 3 và một chu trình độ dài 5. Có $\binom{8}{3} \cdot 2 \cdot 4! = 2688$ phần tử như thế. Đó là phần $2688/20160 = 2/15$ của nhóm.
- Nhóm $\mathrm{PSL}_3(4)$ không có phần tử nào cấp 15. `TestNameGroup` xem xét mọi phần tử của nó.

Vậy chương trình lấy 100 phần tử ngẫu nhiên từ chuỗi. Chỉ một phần tử cấp 15 đã chứng minh rằng nhóm là $A_8$. Nếu không có phần tử nào như thế, câu trả lời là $\mathrm{PSL}_3(4)$. Câu trả lời này sai với xác suất nhiều nhất là $(13/15)^{100} < 10^{-6}$. Như trong @alg:prim-giant, sai lầm chỉ xảy ra ở một phía.

```go file=examples/A15/cfsg/recognize.go region=name
    g := permgroup.New(len(gens[0]), gens)
    names := Recognize(g.Order())
    if len(names) == 2 && names[0] == "A_8" {
        for range 100 {
            if g.Random(r).Order() == 15 {
                return names[:1]
            }
        }
        return names[1:] // wrong with probability (13/15)^100 at most
    }
```

Với hai cách tráo mười hai lá bài, chương trình tìm ra cấp 95040 và in ra $M_{12}$. Với các cặp ở phần 2 trong @thm:cfsg-orders, nó trả về cả hai tên.

::: pitfall pit:cfsg-not-simple (Nhóm phải là nhóm đơn)
Cấp chỉ gọi được tên một nhóm trong số các nhóm *đơn*. Nhóm cyclic $\mathbb{Z}/60$ có cấp của $A_5$. Vậy trước hết ta phải biết rằng $G$ là nhóm đơn, chẳng hạn nhờ tác động của nó trên các khối và nhờ các nhóm con chuẩn tắc của nó. Chương trình không kiểm tra điều này.
:::

Một cái tên chưa phải là điểm kết thúc. Để tính toán trong $G$, ta còn muốn có một đẳng cấu từ $G$ đến nhóm đã biết, theo cả hai chiều. Việc này được gọi là *nhận dạng có tính xây dựng (constructive recognition)*, và nó cần những phương pháp khác.

::: check chk:cfsg-computing
1. Một nhóm đơn có cấp $5616 = 2^4 \cdot 3^3 \cdot 13$. Hãy tìm tên của nó bằng tay.
2. Chương trình trả lời "$A_8$" cho một nhóm đơn và "$\mathrm{PSL}_3(4)$" cho một nhóm đơn khác. Câu trả lời nào trong hai câu có thể sai?
3. Cho một nhóm cấp 7920. Nó có phải là $M_{11}$ không?
:::
