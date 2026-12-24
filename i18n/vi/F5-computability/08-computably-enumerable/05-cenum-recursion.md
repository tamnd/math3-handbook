---
title: Định lý đệ quy
source: content/F5-computability/08-computably-enumerable/05-cenum-recursion.md
source_hash: "1c1c05a8"
translator: agent
reviewed_by: ""
---

Một trình biên dịch, một bộ tối ưu hóa và một chương trình chèn bộ đếm vào một chương trình là các ánh xạ toàn phần tính được $f$ từ chương trình tới chương trình. Mỗi ánh xạ có thể thay đổi hàm mà một chương trình tính. **Định lý đệ quy Kleene** nói rằng mỗi ánh xạ như vậy giữ nguyên hàm của một chương trình nào đó [@kleene1938].

::: theorem thm:cenum-recursion (Định lý đệ quy Kleene)
Với mọi hàm toàn phần tính được $f \colon \mathbb{N} \to \mathbb{N}$, có một $e$ với $\varphi_{f(e)} = \varphi_e$.
:::

::: lean thm:cenum-recursion
:::

Một $e$ như vậy là một *điểm bất động* của $f$. Nó là điểm bất động theo hàm, không theo số: $f(e) = e + 1$ không có số bất động nào, nhưng mỗi điểm bất động $e$ của nó có $P_e$ và $P_{e + 1}$ cùng tính một hàm.

::: proof
Cho $P_c$ là chương trình hai đầu vào mà trên $(x, y)$ chạy $P_x$ trên $x$ và, nếu lần chạy đó dừng với kết quả $z$, thì chạy $P_z$ trên $y$. Cho $d(x) = s^1_1(c, x)$, là hàm toàn phần và tính được theo @thm:halt-smn. Khi đó
$$ \varphi_{d(x)} = \varphi_{\varphi_x(x)} \quad \text{whenever } \varphi_x(x) \downarrow . $$ {#eq:cenum-d}
Hàm hợp $f \circ d$ là toàn phần và tính được. Cho $v$ là một chỉ số của nó. Khi đó $\varphi_v(v) = f(d(v))$ xác định, và @eq:cenum-d cho $\varphi_{d(v)} = \varphi_{f(d(v))}$. Vậy $e = d(v)$ là một điểm bất động.
:::

@fig:cenum-recursion vẽ ba chương trình. Chương trình $P_{d(x)}$ dùng $x$ hai lần, như mã và như dữ liệu, giống hạng thức $x \, x$ bên trong tổ hợp tử $\mathsf{Y}$ của Chương 5 (@thm:lcalc-fixed-point). Hàm $f$ đóng vai trò của $F$, và $v$ đóng vai trò của $\lambda x.\, F (x x)$. Khi đó $e = d(v)$ là cái tương tự của $\mathsf{Y} F$.

::: figure fig:cenum-recursion {fig=f5-cenum-recursion width=1.0}
Ba chương trình của chứng minh. $P_{d(x)}$ trên $y$ chạy $P_x$ trên $x$ rồi chạy chương trình $P_z$ mà lần chạy đó cho ra. $P_v$ trên $x$ cho kết quả $f(d(x))$. Điểm bất động $e = d(v)$ trên $y$ chạy $P_v$ trên $v$, lần chạy này cho ra $f(e)$, rồi chạy $P_{f(e)}$ trên $y$.
:::

Điểm bất động không duy nhất. Mỗi $\operatorname{pad}^k(v)$ cũng là một chỉ số của $f \circ d$ (@prop:halt-padding), nên mỗi $d(\operatorname{pad}^k(v))$ là một điểm bất động. Hàm $d$ là đơn ánh (@exr:halt-smn-length), và $v < \operatorname{pad}(v) < \cdots$, nên $f$ có vô hạn điểm bất động.

Chứng minh là một thuật toán tính một điểm bất động từ một chỉ số của $f$.

::: algorithm alg:cenum-fixed-point (Điểm bất động của một phép biến đổi)
1. đầu vào: một chỉ số $a$ của một hàm toàn phần tính được $f$
2. cho $c$ là chương trình mà trên $(x, y)$ chạy $P_x$ trên $x$ và, với kết quả $z$, chạy $P_z$ trên $y$
3. cho $v$ là một chỉ số của $x \mapsto f(s^1_1(c, x))$, tính từ $a$ theo @thm:halt-smn
4. trả về $e = s^1_1(c, v)$
:::

Hàm Go `FixedPoint` thực hiện @alg:cenum-fixed-point trong một mô hình mà ở đó chương trình là các giá trị Go và định lý s-m-n dựng một closure.

```go file=examples/F5/ce/fixed.go region=fixed
v := &Prog{Name: "v", Run: func(x Val, fuel *int) (Val, bool) {
    xp, isProg := x.(*Prog)
    if !isProg {
        return nil, false
    }
    return f(Diag(xp)), true
}}
return Diag(v)
```

Ở đây `Diag` dựng $d(x)$. Cho $f$ gửi một chương trình $p$ tới chương trình ánh xạ $0$ thành $1$ và $n > 0$ thành $n \cdot p(n - 1)$. Khi đó điểm bất động $e$ tính giai thừa, và các phép kiểm thử kiểm tra $e(5) = 120 = f(e)(5)$. Không chương trình nào trong mô hình gọi chính nó theo tên, vậy mà đệ quy vẫn xuất hiện. Với $f$ gửi $p$ tới chương trình $x \mapsto p(x) + 1$, điểm bất động phải thỏa $\varphi_e = \varphi_e + 1$, nên nó không xác định ở đâu cả, và lần chạy của nó tiêu hết mọi nhiên liệu được cấp.

Định lý cho một chứng minh thứ hai của định lý Rice, như Chương 7 đã báo trước.

::: proof (Chứng minh @thm:rice-rice bằng định lý đệ quy)
Cho $A$ là một tập chỉ số với $a \in A$ và $b \notin A$, và giả sử $A$ quyết định được. Cho $f(x) = b$ với $x \in A$ và $f(x) = a$ với $x \notin A$. Khi đó $f$ là toàn phần và tính được, nên nó có một điểm bất động $e$. Nếu $e \in A$, thì $\varphi_b = \varphi_e$ và $b \notin A$, điều này không thể xảy ra với một tập chỉ số. Nếu $e \notin A$, thì $\varphi_a = \varphi_e$ và $a \in A$, cũng không thể.
:::

Mathlib phát biểu định lý cho các mã của nó dưới tên `Nat.Partrec.Code.fixed_point`: với mọi `f` tính được, có một mã `c` với `(f c).eval = c.eval`.

Điểm bất động cũng có thể được chọn một cách đều theo một tham số.

::: proposition prop:cenum-parameters (Định lý đệ quy có tham số)
Với mọi hàm toàn phần tính được $f \colon \mathbb{N}^2 \to \mathbb{N}$, có một hàm toàn phần tính được $n$ với $\varphi_{n(y)} = \varphi_{f(n(y), y)}$ với mọi $y$.
:::

::: proof
Cho $P_b$ trên $(y, x)$ cho kết quả $f(d(x), y)$, và cho $v(y) = s^1_1(b, y)$. Khi đó $v(y)$ là một chỉ số của $x \mapsto f(d(x), y)$. Cho $n(y) = d(v(y))$. Theo @eq:cenum-d, $\varphi_{n(y)} = \varphi_{\varphi_{v(y)}(v(y))} = \varphi_{f(n(y), y)}$.
:::

::: lean prop:cenum-parameters
:::

Bài báo của Kleene có một dạng khác: với mọi hàm bộ phận tính được $\psi(z, x)$, có một $e$ với $\varphi_e(x) \simeq \psi(e, x)$ (@exr:cenum-kleene1938). Mathlib có dạng này dưới tên `Nat.Partrec.Code.fixed_point₂`. Nó cho phép một chương trình tham chiếu tới chỉ số của chính nó. Để định nghĩa một chương trình, ta có thể viết “trên $x$, cho $e$ là số của chính tôi, rồi ...” và định lý cung cấp $e$ đó.

::: check chk:cenum-recursion
1. Tìm một điểm bất động của $f = \operatorname{pad}$ mà không dùng định lý.
2. Một điểm bất động $e$ của $f$ làm gì nếu $\varphi_{f(x)}$ là hằng $x$ với mọi $x$?
3. Vì sao định lý không cho một $e$ với $f(e) = e$?
:::
