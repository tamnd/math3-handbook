---
title: "Những điều đã biết"
source: content/A20-kac-moody-algebras/08-macdonald-identities/09-macd-next.md
source_hash: "9385b53a"
translator: agent
reviewed_by: ""
---

Macdonald tìm ra các đồng nhất thức cho mọi hệ nghiệm afin, và trước đó Dyson đã tìm ra nhiều đồng nhất thức trong số đó. Lepowsky và Wilson chứng minh các vế tổng của Rogers và Ramanujan bằng các môđun ở mức $3$.

## Mọi hệ nghiệm afin

Macdonald định nghĩa các hệ nghiệm afin và phân loại các hệ bất khả quy rút gọn. Có bảy họ vô hạn và bảy hệ ngoại lệ. Mỗi hệ là một hệ $S(R)$ dựng từ một hệ nghiệm hữu hạn $R$, hoặc là đối ngẫu của một hệ như vậy [@macdonald1972, p. 94]. Ông ghi chú ở cùng trang đó rằng danh sách các sơ đồ của chúng cũng xuất hiện trong công trình của Moody về các đại số Lie Euclid. Định lý chính của ông, Định lý (8.1), là đồng nhất thức tổng quát. Chứng minh của ông tìm nhân tử cuối cùng bằng cách chuyên biệt hóa đồng nhất thức theo hai cách khác nhau và so sánh các kết quả [@macdonald1972, p. 94].

Trong ngôn ngữ của sách này, phát biểu rất ngắn. Với mọi ma trận afin $A$, @thm:wkch-denominator nói rằng
$$ \prod_{\alpha \in \Delta_+} \big(1 - e^{-\alpha}\big)^{\operatorname{mult}\alpha} = \sum_{w \in W} \varepsilon(w)\, e^{w\rho - \rho} , $$
và để viết nó ra một cách tường minh, ta cần các nghiệm và các bội của chúng. Tập sách này chứng minh các danh sách nghiệm trong hai trường hợp mà nó dùng: với $X_\ell^{(1)}$ trong @prop:afla-roots và với $A_2^{(2)}$ trong @prop:afla-a22. Chương này đã tính đồng nhất thức cho các trường hợp đó trong @thm:macd-identity và @prop:macd-quintuple. Với các ma trận xoắn khác, các nghiệm đến từ thể hiện của @thm:afla-twisted, mà Chương 5 chỉ phát biểu, không chứng minh. Báo cáo của Demazure trình bày chứng minh của Kac cho các đồng nhất thức bằng đồng nhất thức mẫu thức [@demazure1977, pp. 198-199]. Báo cáo đó cũng phát biểu các đồng nhất thức với dàn của các đối nghiệm [@demazure1977, p. 192].

## Winquist, Dyson và Atkin

Các trường hợp riêng đã được tìm ra trước bài báo của Macdonald [@macdonald1972, p. 94]. Winquist tìm ra đồng nhất thức cho kiểu $B_2$. Ông dùng dạng đã chuyên biệt hóa, một công thức cho $\varphi^{10}$, để đưa ra một chứng minh sơ cấp cho đồng dư thức Ramanujan $p(11n + 6) \equiv 0 \pmod{11}$ của các số phân hoạch. Dyson đi theo các phương pháp của Winquist và tìm ra nhiều trường hợp, trong đó có các trường hợp với $R$ thuộc các kiểu cổ điển. Atkin tìm ra các trường hợp khác. Không ai trong hai người công bố các trường hợp này. Macdonald cảm ơn Dyson về thư từ trao đổi giữa hai người về chủ đề này [@macdonald1972, p. 95].

Cả Macdonald và Demazure đều nêu riêng một công thức của Dyson [@macdonald1972, p. 94; @demazure1977, p. 192]. Đó là @cor:macd-eta-function với $\mathfrak{sl}_5$. Lấy các nghiệm $\varepsilon_i - \varepsilon_j$ trong không gian con $\sum_i u_i = 0$ của $\mathbb{R}^5$, với tích trong chuẩn, tích trong này là dạng chuẩn hóa. Khi đó $\dot\rho = (2, 1, 0, -1, -2)$, $h^\vee = 5$, $\dim \dot{\mathfrak{g}} = 24$, và $M$ là tập các vectơ nguyên có tổng $0$. Điểm $u = \dot\rho + 5\beta$ chạy trên các vectơ nguyên có tổng $0$ và $u_i \equiv 3 - i \pmod 5$. Công thức số chiều Weyl cho
$$ d(5\beta) = \prod_{i < j} \frac{u_i - u_j}{\dot\rho_i - \dot\rho_j} = \frac{1}{1!\,2!\,3!\,4!} \prod_{i < j} (u_i - u_j) , $$
và số mũ là $|u|^2/10$. Các số $\tau(n)$ của Ramanujan là các hệ số của $q\varphi(q)^{24} = \eta^{24} = \sum_{n \ge 1} \tau(n) q^n$, nên @cor:macd-eta-function cho các số đó. Sắp lại các tọa độ bởi hoán vị chẵn $(u_2, u_1, u_5, u_4, u_3)$. Khi đó
$$ \tau(n) = \frac{1}{288} \sum \prod_{1 \le i < j \le 5} (v_i - v_j) , $$ {#eq:macd-dyson}
trong đó tổng chạy trên các vectơ nguyên $v$ với $v_i \equiv i \pmod 5$, $\sum_i v_i = 0$ và $\sum_i v_i^2 = 10n$. Đây là các điều kiện mà Macdonald đưa ra [@macdonald1972, p. 94].

Với $n = 1$ có đúng một vectơ, $v = (1, 2, -2, -1, 0)$. Mỗi tọa độ có giá trị tuyệt đối nhỏ nhất trong lớp của nó, và chỉ riêng các bình phương này đã có tổng bằng $10$. Mười hiệu $v_i - v_j$ có tích bằng $288$, nên $\tau(1) = 1$. Hàm `DysonTau` cộng các số hạng của @eq:macd-dyson.

```go file=examples/A20/macdonald/macdonald.go region=dyson
// DysonTau returns τ(1), ..., τ(n) from the Macdonald identity of sl5: τ(k) is the sum of
// Π_{i<j} (v_i - v_j) / 288 over the integer vectors v with v_i ≡ i (mod 5), Σ v_i = 0 and Σ v_i^2 = 10k.
func DysonTau(n int) []int64 {
    r := 0
    for r*r <= 10*n {
        r++
    }
    tau := make([]int64, n+1)
    v := make([]int64, 5)
    var rec func(i int, sum, sq int64)
    rec = func(i int, sum, sq int64) {
        if sq > int64(10*n) {
            return
        }
        if i == 5 {
            if sum != 0 || sq%10 != 0 || sq == 0 {
                return
            }
            p := int64(1)
            for a := range 5 {
                for b := a + 1; b < 5; b++ {
                    p = mul(p, v[a]-v[b])
                }
            }
            if p%288 != 0 {
                panic("macdonald: the product is not divisible by 288")
            }
            tau[sq/10] = add(tau[sq/10], p/288)
            return
        }
        for x := -r; x <= r; x++ {
            if ((x-(i+1))%5+5)%5 == 0 {
                v[i] = int64(x)
                rec(i+1, sum+int64(x), sq+int64(x*x))
            }
        }
    }
    rec(0, 0, 0)
    return tau[1:]
}

```

Phép kiểm thử `TestDysonTau` so sánh kết quả với các hệ số của $q\varphi(q)^{24}$ với $n \le 12$: $\tau(2) = -24$, $\tau(3) = 252$, $\tau(4) = -1472$, và cứ thế.

## Các vế tổng của Rogers và Ramanujan

@prop:macd-level-three cho các tích. Các tổng của @eq:macd-rogers-ramanujan cần nhiều hơn công thức đặc trưng, cụ thể là cấu trúc bên trong của các môđun ở mức $3$. Các bài báo trước đó của Lepowsky và Wilson đã đưa ra một chứng minh bằng đại số Lie, nhưng lời giải thích của chứng minh đó cho điều kiện hiệu hai còn để lại nhiều câu hỏi chưa có lời đáp [@lepowskywilson1984, pp. 200-201]. Trong bài báo năm 1984, hai ông dựng các đại số toán tử mới trên các môđun chuẩn (standard modules). Các hệ thức giữa các toán tử này viết mỗi đơn thức theo chúng thành một tổ hợp tuyến tính, có thể vô hạn, của các đơn thức có các chỉ số hơn kém nhau ít nhất $2$. Đây là lời giải thích của hai ông cho điều kiện hiệu hai [@lepowskywilson1984, p. 201].

Với các toán tử này, các đặc trưng đã chuyên biệt hóa chính cho các đồng nhất thức Euler ở mức $2$ và các đẳng thức Rogers-Ramanujan ở mức $3$ [@lepowskywilson1984, p. 277].
