---
title: "Các bậc Turing"
source: content/F5-computability/11-turing-degrees/05-tdeg-degrees.md
source_hash: "1e042cb3"
translator: agent
reviewed_by: ""
---

Tính khả quy Turing là một tiền thứ tự (@prop:ahier-preorder), nên nó gộp các tập thành các bậc như $\le_m$ đã làm.

::: definition def:tdeg-turing-degree (Bậc Turing)
**Bậc Turing** của một tập $A$ là $\deg(A) = \{ B : B \equiv_T A \}$. Ta viết $\deg(A) \le \deg(B)$ nếu $A \le_T B$, và $\deg(A) < \deg(B)$ nếu $A <_T B$. Đặt $\mathbf{0} = \deg(\emptyset)$ và $\mathbf{0}' = \deg(\emptyset')$. Một bậc là *c.e.* nếu nó chứa một tập c.e.
:::

::: lean def:tdeg-turing-degree
:::

Các chữ in đậm $\mathbf{a}, \mathbf{b}, \dots$ ký hiệu các bậc. Thứ tự được định nghĩa tốt và là một thứ tự bộ phận, như với các bậc m. $\mathbf{0}$ là tập các tập quyết định được, và nó là bậc nhỏ nhất, vì một tập quyết định được là $\le_T$ mọi tập. $\mathbf{0}' = \deg(K)$ theo @prop:ahier-empty-jump. Phép nối $\deg(A) \vee \deg(B) = \deg(A \oplus B)$ là cận trên nhỏ nhất (@exr:tdeg-join-lub). Bước nhảy $\deg(A)' = \deg(A')$ được định nghĩa tốt theo @prop:ahier-jump-monotone, và $\mathbf{a} < \mathbf{a}'$ theo @thm:ahier-jump. Mọi tập c.e. là $\le_1 \emptyset'$ theo cùng định lý đó, nên mọi bậc c.e. nằm trong khoảng từ $\mathbf{0}$ tới $\mathbf{0}'$. @fig:tdeg-degrees vẽ các sự kiện này.

::: figure fig:tdeg-degrees {fig=f5-tdeg-degrees width=0.9}
Các bậc Turing, với $\mathbf{0}$ ở dưới cùng. Bước nhảy đưa mỗi bậc lên cao hơn: $\mathbf{0} < \mathbf{0}' < \mathbf{0}''$. Hình thoi tô đậm chứa các bậc bằng hoặc dưới $\mathbf{0}'$, trong đó có mọi bậc c.e., và hình thoi nét đứt chứa các bậc nằm giữa $\mathbf{0}'$ và $\mathbf{0}''$. Các bậc $\mathbf{a}$ và $\mathbf{b}$ của @thm:tdeg-kleene-post không so sánh được, nằm dưới $\mathbf{0}'$, và phép nối $\mathbf{a} \vee \mathbf{b}$ của chúng nằm trên cả hai.
:::

::: proposition prop:tdeg-uncountable (Các bậc đếm được, nhiều không đếm được) {lean="none: thư viện này chưa có cách đánh số các hàm tính được với một lời sấm"}
Mỗi bậc là một tập đếm được, và chỉ có đếm được bậc nằm dưới một bậc cho trước. Có không đếm được bậc.
:::

::: proof
Cố định $A$. Mỗi $B \le_T A$ có $\chi_B = \varphi^A_e$ với một $e$ nào đó, và mỗi $e$ cho nhiều nhất một tập $B$. Vậy chỉ có đếm được tập là $\le_T A$, điều này chứng minh hai khẳng định đầu. Nếu chỉ có đếm được bậc, thì tập tất cả các tập con của $\mathbb{N}$ sẽ là hợp của đếm được tập đếm được, do đó đếm được (@prop:card-countable-union). Điều này mâu thuẫn với @thm:cantor-power-set.
:::

## Hai bậc không so sánh được

Có phải hai bậc bất kỳ đều so sánh được không? Kleene và Post chỉ ra rằng không, ngay cả dưới $\mathbf{0}'$ [@kleenepost1954]. Ta dựng $A$ và $B$ bằng các xâu hữu hạn gồm các chữ số $0$ và $1$, như trong @prop:ahier-use. Một xâu $\tau'$ *mở rộng* $\tau$ nếu $\tau$ là một đoạn đầu của $\tau'$. Ta viết $\varphi^\tau_e(x) = y$ nếu lần chạy của chương trình có lời sấm $e$ trên $x$ dừng với đầu ra $y$ và chỉ hỏi về các số $z$ nhỏ hơn độ dài $|\tau|$ của $\tau$, với câu trả lời có đúng khi $\tau(z) = 1$.

::: theorem thm:tdeg-kleene-post (Kleene và Post) {lean="none: chứng minh là một cách dựng bằng mở rộng hữu hạn, và chứng minh này dài"}
Có các tập $A, B \le_T \emptyset'$ với $A \not\le_T B$ và $B \not\le_T A$. Vậy $\deg(A)$ và $\deg(B)$ là các bậc không so sánh được nằm dưới $\mathbf{0}'$.
:::

Ta đáp ứng các yêu cầu $R_{2e}$: $\chi_A \ne \varphi^B_e$, và $R_{2e + 1}$: $\chi_B \ne \varphi^A_e$, với mọi $e$. Gộp lại, chúng nói rằng $A \not\le_T B$ và $B \not\le_T A$.

::: algorithm alg:tdeg-kleene-post (Các mở rộng hữu hạn)
Đầu vào: lời sấm $\emptyset'$. Lúc đầu $\sigma$ và $\tau$ là các xâu rỗng.

1. Ở bước $2e$, đặt $x = |\sigma|$. Hỏi $\emptyset'$ xem có một $\tau'$ nào mở rộng $\tau$ với $\varphi^{\tau'}_e(x)$ xác định hay không.
2. Nếu có, duyệt các cặp $(\tau', t)$ theo thứ tự tăng dần của mã của chúng. Lấy cặp đầu tiên sao cho $\tau'$ mở rộng $\tau$ và $\varphi^{\tau'}_e(x)$ dừng trong vòng $t$ bước, và cho $y$ là đầu ra của nó. Thay $\tau$ bằng $\tau'$, và nối vào $\sigma$ bit $1$ nếu $y = 0$ và bit $0$ nếu $y \ne 0$. Nếu không, nối $0$ vào $\sigma$.
3. Ở bước $2e + 1$, làm như vậy với $\sigma$ và $\tau$ đổi chỗ cho nhau.
4. $A$ là tập các $z$ với $\sigma(z) = 1$ ở một bước nào đó, và $B$ cũng vậy với $\tau$.
:::

::: proof (Chứng minh @thm:tdeg-kleene-post)
Câu hỏi ở bước 1 có dạng $\exists \tau' \, \exists t \, D(\tau', t, e, x, \tau)$, trong đó $D$ nói rằng $\tau'$ mở rộng $\tau$ và rằng lần chạy của $e$ trên $x$ với các câu trả lời của $\tau'$ dừng trong vòng $t$ bước. $D$ quyết định được theo @prop:ahier-use. Một xâu nhị phân $\tau$ được mã hóa bởi số có các chữ số nhị phân là $1\tau$, và bộ ba $(e, x, \tau)$ được mã hóa bởi hàm ghép cặp (@alg:rgm-pair). Vậy tập các câu hỏi này là c.e., và nó là $\le_1 \emptyset'$ theo @thm:ahier-jump. Nếu câu trả lời là có, việc duyệt ở bước 2 qua các mã của các cặp $(\tau', t)$ kết thúc. Mỗi bước nối một bit vào xâu của chính nó, nên cả hai xâu đều lớn lên mãi, và $A$ và $B$ được xác định. Để quyết định $z \in A$ với lời sấm $\emptyset'$, ta chạy các bước cho tới khi $|\sigma| > z$. Vậy $A \le_T \emptyset'$, và $B \le_T \emptyset'$ theo cùng cách.

Xét bước $2e$. Nếu câu trả lời là có, thì $\tau'$ là một đoạn đầu của $\chi_B$, vì các bước sau chỉ mở rộng $\tau'$. Vậy $\varphi^B_e(x) = y$ theo @prop:ahier-use, và $\chi_A(x) \ne y$ theo cách chọn bit. Nếu câu trả lời là không, giả sử $\varphi^B_e(x)$ xác định. Lần chạy của nó hỏi hữu hạn câu hỏi, nên đoạn đầu của $B$ có độ dài nào đó vượt quá chúng và vượt quá $|\tau|$ là một xâu $\tau'$ mở rộng $\tau$ với $\varphi^{\tau'}_e(x)$ xác định. Điều này mâu thuẫn với câu trả lời. Vậy $\varphi^B_e(x)$ không xác định, và một lần nữa $\chi_A \ne \varphi^B_e$. Bước $2e + 1$ cũng vậy.
:::

Hàm Go `KleenePost` thay câu hỏi gửi tới $\emptyset'$ bằng việc tìm các lần chạy có nhiều nhất $200$ bước. Ở mỗi câu hỏi mới, nó thử câu trả lời không trước, và nó tìm ra một lần chạy ngắn nhất.

```go file=examples/F5/priority/priority.go region=extend
out, ext, ok := Extend(opp[i/2], str[other], x, limit)
bit := 0 // no run halts: φ(x) is undefined on every extension
if ok {
    str[other] = ext // keep the run of φ(x) on every later extension
    if out == 0 {
        bit = 1 // so that χ(x) = 1 ≠ 0 = φ(x)
    }
}
str[own] = append(str[own], bit)
```

Cho lần chạy, ta để bốn chương trình có lời sấm của `Opponents` đóng vai $\varphi_0, \dots, \varphi_3$. `Wait` hỏi về $x, x + 1, \dots$ cho tới khi lời sấm nói có, rồi dừng với đầu ra $0$. `Zero` dừng ngay với đầu ra $0$. `NextIn` của Chương 10 xuất ra $y \ge x$ nhỏ nhất trong lời sấm, và `Loop` không bao giờ dừng. @fig:tdeg-finite-extension cho thấy tám bước. Ở bước $0$, `Wait` trên $0$ dừng khi $\tau = 1$, với đầu ra $0$, nên $\sigma = 1$. Ở bước $4$, `NextIn` trên $3$ dừng với đầu ra $3$ khi $\tau = 1111$, nên $\sigma$ nhận bit $0$. `Loop` không có lần chạy nào dừng. Các xâu cuối cùng là $\sigma = 111010$ và $\tau = 111100$.

::: figure fig:tdeg-finite-extension {fig=f5-tdeg-finite-extension width=1.0}
Các xâu $\sigma$ (cho $A$) và $\tau$ (cho $B$) sau mỗi bước của `KleenePost` chống lại `Opponents`. Bit mới của xâu của chính nó được đóng khung, và các bit mà lần chạy của $\varphi(x)$ cố định trong xâu kia được tô đậm. Cột cuối cho đầu ra của lần chạy, hoặc một gạch ngang khi không có lần chạy nào dừng.
:::

::: check chk:tdeg-degrees
1. $\deg(K) = \deg(\overline{K})$ có đúng không? $\deg_m(K) = \deg_m(\overline{K})$ có đúng không?
2. Ở bước 2 của @alg:tdeg-kleene-post, vì sao không luôn nối $1 - y$?
3. Các tập $A$ và $B$ của @thm:tdeg-kleene-post có là c.e. không?
:::
