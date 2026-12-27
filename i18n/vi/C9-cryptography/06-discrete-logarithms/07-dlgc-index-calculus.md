---
title: "Phương pháp tính chỉ số"
source: content/C9-cryptography/06-discrete-logarithms/07-dlgc-index-calculus.md
source_hash: "8cbb96b3"
translator: agent
reviewed_by: ""
---

Cận của Shoup trong @sec:dlgc-generic đúng với các thuật toán chỉ nhìn thấy nhóm qua phép toán nhóm. Trong $(\mathbb{Z}/p\mathbb{Z})^\times$, một phần tử là một số nằm giữa 1 và $p - 1$, và một số có một phân tích ra thừa số nguyên tố. Phương pháp của mục này, **phương pháp tính chỉ số**, dùng phân tích đó. Phương pháp tìm lôgarit của một vài số nguyên tố nhỏ trước, rồi từ các lôgarit này tìm lôgarit của một phần tử bất kỳ. Chi phí của phương pháp tăng chậm hơn mọi lũy thừa của $p$. Đây là lý do một số nguyên tố $p$ cho cuộc trao đổi phải có hàng nghìn bit, trong khi một nhóm đường cong 256 bit là đủ.

## Các hệ thức trên các số nguyên tố nhỏ

Cho $p$ là một số nguyên tố và $r$ là một căn nguyên thủy modulo $p$ (@def:ord-primitive-root), để $r$ có cấp $p - 1$. Ký hiệu $\log y$ là chỉ số của $y$ theo cơ số $r$ (@def:ord-index), một số dư modulo $p - 1$. Vì $r^{\log y + \log z} = yz$, lôgarit của một tích là tổng của các lôgarit modulo $p - 1$.

Chọn một cận $B$ và lấy cơ sở nhân tử là các số nguyên tố $p_1, \ldots, p_n$ không vượt quá $B$. Một số là $B$-[[smooth-number|trơn]] nếu mọi ước nguyên tố của số đó đều không vượt quá $B$. Bây giờ lấy một số mũ $k$ và tính $r^k \bmod p$. Nếu số này trơn, chẳng hạn $r^k \equiv p_1^{e_1} \cdots p_n^{e_n} \pmod p$, thì lấy lôgarit của hai vế ta được một phương trình tuyến tính
$$ k \equiv e_1 \log p_1 + \cdots + e_n \log p_n \pmod{p - 1} $$ {#eq:dlgc-relation}
với $n$ ẩn $\log p_1, \ldots, \log p_n$. Một phương trình như vậy là một hệ thức. Với đủ hệ thức, hệ chỉ có một nghiệm, và nghiệm đó cho lôgarit của các phần tử trong cơ sở nhân tử. Sau đó, với một phần tử đích $t$, ta tìm một số mũ $s$ sao cho $t r^s \bmod p$ trơn. Nếu $t r^s \equiv p_1^{f_1} \cdots p_n^{f_n}$, thì $\log t \equiv f_1 \log p_1 + \cdots + f_n \log p_n - s$. Tên của phương pháp đến từ từ cũ “chỉ số” (index) để gọi lôgarit rời rạc.

Phần đại số tuyến tính có một khó khăn. Môđun $p - 1$ không phải là số nguyên tố, nên $\mathbb{Z}/(p - 1)\mathbb{Z}$ không phải là một trường, và phép khử Gauss có thể gặp một phần tử trụ không khả nghịch. Cách chữa là định lý phần dư Trung Hoa. Nếu $p - 1$ là tích của các số nguyên tố phân biệt $\ell$, ta giải hệ modulo mỗi $\ell$, ở đó phép khử dùng được, rồi ghép các nghiệm lại. Với một số nguyên tố an toàn $p = 2q + 1$, các số nguyên tố đó là $2$ và $q$. (Khi bình phương của một số nguyên tố chia hết $p - 1$, người ta giải modulo lũy thừa của số nguyên tố đó bằng phép nâng; ta không cần trường hợp này.)

::: algorithm alg:dlgc-index-calculus (Phương pháp tính chỉ số modulo một số nguyên tố)
1. đầu vào: một số nguyên tố $p$ với $p - 1 = \ell_1 \cdots \ell_m$, trong đó các $\ell_i$ là các số nguyên tố phân biệt, một căn nguyên thủy $r$, một phần tử đích $t$, và các số nguyên tố $p_1, \ldots, p_n$ không vượt quá một cận $B$
2. lặp lại: chọn một số mũ $k$ và tính $y = r^k \bmod p$
3. $\quad$ nếu $y = p_1^{e_1} \cdots p_n^{e_n}$, giữ hệ thức $(e_1, \ldots, e_n; k)$ nếu hệ thức này làm tăng hạng của các hệ thức đã giữ modulo một $\ell_i$ nào đó
4. cho đến khi các hệ thức đã giữ có hạng $n$ modulo mọi $\ell_i$
5. giải @eq:dlgc-relation modulo mỗi $\ell_i$, và ghép các nghiệm thành $L_j \equiv \log p_j \pmod{p - 1}$ bằng định lý phần dư Trung Hoa
6. lặp lại: chọn một số mũ $s$ cho đến khi $t r^s \bmod p = p_1^{f_1} \cdots p_n^{f_n}$
7. trả về $(f_1 L_1 + \cdots + f_n L_n - s) \bmod (p - 1)$
:::

Vì sao câu trả lời đúng? Các lôgarit thật thỏa mãn mọi hệ thức. Modulo mỗi $\ell_i$, các hệ thức đã giữ tạo thành một hệ có hạng $n$ với $n$ ẩn trên trường $\mathbb{Z}/\ell_i\mathbb{Z}$. Vậy hệ có đúng một nghiệm, và nghiệm đó là ảnh của các lôgarit thật modulo $\ell_i$. Theo định lý phần dư Trung Hoa, $L_j$ là lôgarit thật modulo $p - 1$. Bước cuối đúng theo quy tắc cho tích. Vòng lặp của các bước 2 đến 4 dừng khi các lũy thừa trơn đạt hạng đầy đủ, và điều này xảy ra: lũy thừa $r^{\log p_j}$ là số nguyên tố $p_j$, một hệ thức chỉ có một số mũ khác $0$.

Các bước 2 đến 5 không dùng $t$. Các bước này chỉ phụ thuộc vào $p$, $r$ và cơ sở nhân tử. Ta sẽ trở lại điều này ở dưới.

## Ví dụ modulo 2039

Ta lấy số nguyên tố mẫu $p = 2039$, căn nguyên thủy 7, và cơ sở nhân tử $2, 3, 5, 7$, với $p - 1 = 2 \cdot 1019$. Ta lần lượt thử $k = 1, 2, 3, \ldots$, như chương trình làm. @fig:dlgc-relations cho thấy mọi lũy thừa $7^k \bmod 2039$: 188 trong số 2037 giá trị là trơn, khoảng 9 phần trăm.

::: example ex:dlgc-index-calculus (Phương pháp tính chỉ số modulo 2039)
Lũy thừa trơn đầu tiên là $7^1 = 7$, cho $\log 7 = 1$. Các lũy thừa $7^2$ và $7^3$ không cho gì mới. Các lũy thừa trơn tiếp theo là
$$ 7^{232} \equiv 1944 = 2^3 \cdot 3^5 , \qquad 7^{276} \equiv 243 = 3^5 , \qquad 7^{312} \equiv 1620 = 2^2 \cdot 3^4 \cdot 5 , $$
với một số lũy thừa xen giữa, chẳng hạn $7^{277} = 3^5 \cdot 7$, không làm tăng hạng. Các hệ thức là
$$ 3 L_2 + 5 L_3 \equiv 232 , \qquad 5 L_3 \equiv 276 , \qquad 2 L_2 + 4 L_3 + L_5 \equiv 312 \pmod{2038} . $$
Ở đây ta gặp may: hệ có dạng tam giác, và các phần tử trụ 5 và 3 nguyên tố cùng nhau với 2038, nên ta chia được mà không cần định lý phần dư Trung Hoa. Với $5^{-1} \equiv 1223$ và $3^{-1} \equiv 1359 \pmod{2038}$, ta được $L_3 = 276 \cdot 1223 \bmod 2038 = 1278$. Khi đó $3 L_2 \equiv 232 - 5 \cdot 1278 \equiv 1994$, nên $L_2 = 1994 \cdot 1359 \bmod 2038 = 1344$. Cuối cùng, $L_5 \equiv 312 - 2 \cdot 1344 - 4 \cdot 1278 \equiv 664$. Kiểm tra lại: $7^{1344} \equiv 2$, $7^{1278} \equiv 3$ và $7^{664} \equiv 5 \pmod{2039}$.

Bây giờ đến phần tử đích $t = 572$. Các giá trị $572 \cdot 7^s$ với $s = 0, 1, 2, 3, 4$ là
$$ 572 = 2^2 \cdot 11 \cdot 13 , \quad 1965 = 3 \cdot 5 \cdot 131 , \quad 1521 = 3^2 \cdot 13^2 , \quad 452 = 2^2 \cdot 113 , \quad 1125 = 3^2 \cdot 5^3 , $$
và giá trị cuối là trơn. Vậy
$$ \log 572 \equiv 2 \cdot 1278 + 3 \cdot 664 - 4 = 4544 \equiv 468 \pmod{2038} . $$
Nhóm mẫu dùng cơ số $g = 4$, và $\log 4 = 2 \cdot 1344 \bmod 2038 = 650$. Nếu $4^x = 572$, thì $650 x \equiv 468 \pmod{2038}$. Chia cho 2: $325 x \equiv 234 \pmod{1019}$, và do đó $x = 123$, số mũ bí mật của @sec:dlgc-opening.
:::

Khối lượng công việc là 312 phép lũy thừa cho các hệ thức và 5 phép cho phần tử đích. Các con chuột túi của @ex:dlgc-kangaroo cần 102 bước nhảy cho cùng lôgarit này, nên ở cỡ này phương pháp không được lợi gì. Cái lợi của phương pháp chỉ hiện ra khi $p$ lớn, như phần tiếp theo giải thích.

::: figure fig:dlgc-relations {fig=c9-dlgc-relations width=0.85}
Các giá trị $7^k \bmod 2039$ với $k = 1, \ldots, 2037$. Chấm nhạt: mọi giá trị. Chấm đậm: 188 giá trị trơn trên $2, 3, 5, 7$. Các vòng tròn đánh dấu các hệ thức $k = 232$, $276$ và $312$ của @ex:dlgc-index-calculus. Các chấm đậm nằm trên các vệt: nếu $y = 7^k$ trơn và $2y < 2039$, thì $7^{k + 1344} = 2y$ cũng trơn, và điều tương tự đúng với 3, 5 và 7.
:::

Chương trình tìm các hệ thức theo cùng thứ tự, giải modulo 2 và modulo 1019, rồi ghép các nghiệm. Phép thử của chương trình kiểm tra bốn lôgarit, các số mũ đã giữ $1, 232, 276, 312$, độ dịch $s = 4$ và câu trả lời 123.

```go file=examples/C9/dlog/dlog.go region=index-calculus
// Smooth returns the exponents of y over the primes of base, and false if y
// has another prime factor.
func Smooth(y int64, base []int64) ([]int64, bool) {
    e := make([]int64, len(base))
    for i, b := range base {
        for y%b == 0 {
            y /= b
            e[i]++
        }
    }
    return e, y == 1
}

// FactorBase finds the logarithms to the primitive root r modulo p of the
// primes of base. The order p - 1 must be a product of the distinct primes of
// ell. The powers r^k for k = 1, 2, ... give the relations; for each prime of
// ell a relation is kept when it raises the rank modulo that prime. It returns
// the logarithms and the exponents k of the kept relations.
func FactorBase(p, r int64, base, ell []int64) (logs []int64, used []int64) {
    n := len(base)
    rows := make([][][]int64, len(ell)) // kept rows (exponents, then k) for each prime
    keptK := map[int64]bool{}
    for k := int64(1); k < p-1; k++ {
        full := true
        for i := range ell {
            if len(rows[i]) < n {
                full = false
            }
        }
        if full {
            break
        }
        e, ok := Smooth(powMod(r, k, p), base)
        if !ok {
            continue
        }
        row := append(append([]int64{}, e...), k)
        for i, l := range ell {
            if len(rows[i]) < n && rank(append(rows[i], row), n, l) > len(rows[i]) {
                rows[i] = append(rows[i], row)
                keptK[k] = true
            }
        }
    }
    sols := make([][]int64, len(ell))
    for i, l := range ell {
        sols[i] = solve(rows[i], n, l)
    }
    logs = make([]int64, n)
    for j := 0; j < n; j++ {
        rs := make([]int64, len(ell))
        for i := range ell {
            rs[i] = sols[i][j]
        }
        logs[j] = crt(rs, ell)
    }
    for k := int64(1); k < p-1; k++ {
        if keptK[k] {
            used = append(used, k)
        }
    }
    return logs, used
}

// TargetLog finds the logarithm of t to r modulo p: it looks for s with
// t r^s smooth over base, and returns the logarithm and s.
func TargetLog(p, r, t int64, base, logs []int64) (int64, int64) {
    for s := int64(0); s < p-1; s++ {
        if e, ok := Smooth(t*powMod(r, s, p)%p, base); ok {
            x := -s
            for i := range base {
                x += e[i] * logs[i]
            }
            return ((x % (p - 1)) + p - 1) % (p - 1), s
        }
    }
    return -1, -1
}
```

## Chi phí, và các kích thước mà chi phí đòi hỏi

Một cận $B$ lớn hơn làm cho các số trơn phổ biến hơn, nhưng thêm ẩn, nên cần nhiều hệ thức hơn và hệ tuyến tính lớn lên. Lựa chọn tốt nhất của $B$ cân bằng hai yếu tố này. Adleman đã chỉ ra rằng với một lựa chọn tốt, phương pháp chạy trong thời gian dưới mũ [@adleman1979]. Theo ký hiệu $L_x[\alpha, c]$ của @eq:eccr-subexp, phương pháp thuần túy tốn $L_p[1/2, c]$ với một hằng số $c$. Phép đếm này dựa trên một ước lượng về số lượng các số trơn nhỏ hơn $p$, và @exr:dlgc-relations yêu cầu ước lượng đó. Sàng trường số thay các số nguyên trơn bằng các phần tử trơn của một vành các số nguyên đại số. Với lôgarit rời rạc modulo $p$, thời gian chạy của sàng trường số là $L_p[1/3, (64/9)^{1/3}]$ [@adrian2015], cùng hàm như khi phân tích ra thừa số một số nguyên cùng cỡ trong T4.

Chi phí phụ thuộc vào $p$ chứ không phụ thuộc vào cấp $q$ của nhóm con mà cuộc trao đổi dùng. Một lôgarit trong nhóm con cũng là một lôgarit trong $(\mathbb{Z}/p\mathbb{Z})^\times$. Vậy có hai kích thước phải chọn. Số nguyên tố $q$ phải chống được các phương pháp tổng quát của @sec:dlgc-generic, và số nguyên tố $p$ phải chống được phương pháp tính chỉ số. Với các đường cong eliptic trên trường nguyên tố, tính đến năm 2026 chưa ai biết một phương pháp tương tự phương pháp tính chỉ số (@sec:eccr-attacks), nên một đường cong chỉ cần kích thước thứ nhất. Bảng cho các kích thước mà hướng dẫn của NIST gắn với mỗi mức an toàn [@barker2020, Bảng 2].

| Mức an toàn tính bằng bit | Số bit tối thiểu của $p$ | Số bit tối thiểu của $q$ | Số bit tối thiểu của một nhóm đường cong |
| --- | --- | --- | --- |
| 112 | 2048 | 224 | 224 |
| 128 | 3072 | 256 | 256 |
| 192 | 7680 | 384 | 384 |
| 256 | 15360 | 512 | 512 |

Cột của $q$ và cột của đường cong bằng nhau. Cả hai cột đều do cận tổng quát quyết định: $2^{128}$ phép toán cần một nhóm có khoảng $2^{256}$ phần tử. Cột của $p$ tăng nhanh hơn nhiều, vì phương pháp tính chỉ số là dưới mũ. Các kích thước này là các đánh giá về các thuật toán đã biết tại một thời điểm, không phải các định lý.

## Một số nguyên tố cho nhiều cuộc trao đổi

Các bước 2 đến 5 của @alg:dlgc-index-calculus chỉ phụ thuộc vào $p$. Điều tương tự đúng với sàng trường số: một phần tính toán trước lớn chỉ phụ thuộc vào $p$, và sau phần đó, mỗi lôgarit mới được tính nhanh. Năm 2015, Adrian và các cộng sự đã nghiên cứu ý nghĩa của điều này đối với cuộc trao đổi như cách cuộc trao đổi được dùng trên Internet [@adrian2015]. Với các số nguyên tố 512 bit, phần tính toán trước của họ mất 7 ngày cho mỗi số nguyên tố, và sau đó thời gian tính một lôgarit có trung vị là 70 giây. Họ cũng phát hiện rằng nhiều máy chủ dùng cùng một vài số nguyên tố tiêu chuẩn, nên một phần tính toán trước dùng được để tấn công tất cả các máy chủ đó. Với các số nguyên tố 1024 bit, họ ước lượng rằng phép tính này khả thi đối với một kẻ tấn công có nguồn lực của một nhà nước.

Bài học nằm ở định nghĩa. @def:dlgc-cdh đòi kẻ tấn công thắng trên một cuộc trao đổi mới, nhưng thuật toán sinh nhóm là cố định, và kẻ tấn công có thể bỏ ra một thời gian dài cho nhóm trước khi có cuộc trao đổi nào. Một cận an toàn cho một cuộc trao đổi không nói gì về phần thưởng của một phần tính toán trước phá được một triệu cuộc trao đổi với cùng $p$. Cách chữa là một số nguyên tố đủ lớn để ngay cả phần tính toán trước cũng nằm ngoài tầm với, hoặc một nhóm đường cong.

Các nhóm nghiên cứu công bố các phép tính như vậy. Năm 2019, một nhóm đã tính một lôgarit rời rạc modulo một số nguyên tố có 240 chữ số thập phân, tức là 795 bit [@boudot2020]. Đây là một nhận định về tình hình của một năm, và từ đó đến nay có thể đã có những phép tính lớn hơn.

::: check chk:dlgc-index-calculus
Dùng các lôgarit $L_2 = 1344$, $L_3 = 1278$ và $L_5 = 664$ của @ex:dlgc-index-calculus để tìm lôgarit của $360 = 2^3 \cdot 3^2 \cdot 5$ theo cơ số 7 modulo 2039. Vì sao các hệ thức đã giữ phải có hạng 4 modulo 2 cũng như modulo 1019?
:::
