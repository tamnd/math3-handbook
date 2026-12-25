---
title: "Nghịch lý Girard"
source: content/F7-type-theory/10-universes/05-univ-girard-paradox.md
source_hash: "35614b72"
translator: agent
reviewed_by: ""
---

Mục này giữ lời hứa của F4: một lý thuyết kiểu có một kiểu của mọi kiểu thì không nhất quán (@prop:typ-no-type-in-type). Ta đưa ra hạng thức ngắn của Hurkens, kiểm tra nó bằng tay và bằng chương trình, và cho thấy rằng nó không bao giờ đạt tới một dạng chuẩn tắc.

## Các hệ

Hệ kiểu thuần λ* có một loại $*$, tiên đề $* : *$ và quy tắc $(*, *)$ (@def:dept-pts). Đó là lý thuyết năm 1971 của Martin-Löf khi bỏ đi các kiểu khác của nó. **Nghịch lý Girard** là sự kiện rằng λ* không nhất quán, hoặc là hạng thức chứng minh điều đó. Hurkens làm việc trong một hệ yếu hơn, λU⁻, với các loại $*$, $\square$ và $\triangle$, các tiên đề $* : \square$ và $\square : \triangle$, và các quy tắc $(*, *)$, $(\square, *)$, $(\square, \square)$ và $(\triangle, \square)$ [@hurkens1995]. Không loại nào trong λU⁻ là hạng thức của chính nó. Quy tắc $(\triangle, \square)$ là thứ mà phép tính các cấu trúc thiếu: nó tạo ra một kind lượng hóa trên mọi kind.

Viết $\bot = \Pi q{:}*.\,q$ và $\neg A = A \to \bot$, và với một kind $X$, viết $\mathcal{P}X$ cho $X \to *$, tức các vị từ trên $X$. Hạng thức của Hurkens được dựng từ các định nghĩa
$$ U = \Pi X{:}\square.\,((\mathcal{P}\mathcal{P}X \to X) \to \mathcal{P}\mathcal{P}X), \qquad \sigma = \lambda s{:}U.\,s\,U\,\tau, $$
$$ \tau = \lambda t{:}\mathcal{P}\mathcal{P}U.\,\lambda X{:}\square.\,\lambda f{:}\mathcal{P}\mathcal{P}X \to X.\,\lambda p{:}\mathcal{P}X.\,t\,(\lambda x{:}U.\,p\,(f\,(x\,X\,f))), $$
$$ \Delta = \lambda y{:}U.\,\neg\,\Pi p{:}\mathcal{P}U.\,(\sigma\,y\,p \to p\,(\tau\,(\sigma\,y))), \qquad \Omega = \tau\,(\lambda p{:}\mathcal{P}U.\,\Pi x{:}U.\,(\sigma\,x\,p \to p\,x)). $$ {#eq:univ-hurkens-defs}
Ở đây $U : \square$ theo quy tắc $(\triangle, \square)$, còn $\tau : \mathcal{P}\mathcal{P}U \to U$, $\sigma : U \to \mathcal{P}\mathcal{P}U$, $\Delta : \mathcal{P}U$ và $\Omega : U$. Trong λ*, cũng các hạng thức đó định kiểu được với $*$ thay cho $\square$.

## Đọc các hạng thức

Hãy đọc một phần tử của $U$ như một điểm, một vị từ $p : \mathcal{P}U$ như một lớp các điểm, và $\sigma\,x$ như một lớp các lớp. Ta nói $y$ là một phần tử đứng trước của $x$ khi $y$ thuộc mọi lớp của $\sigma\,x$, và một lớp $p$ là quy nạp khi $\sigma\,x\,p$ kéo theo $p\,x$ với mọi $x$. Điểm $\Omega$ là $\tau$ của lớp các lớp quy nạp, và $\Delta$ chứa các điểm $y$ mà $\tau\,(\sigma\,y)$ không phải là phần tử đứng trước của chúng.

Ánh xạ $\sigma$ gần như là một phép co rút của $U$ lên $\mathcal{P}\mathcal{P}U$, với $\tau$ là lát cắt của nó. Một bước β cho $\sigma\,(\tau\,t) \to \tau\,t\,U\,\tau$, và ba bước nữa cho $\lambda p{:}\mathcal{P}U.\,t\,(\lambda x{:}U.\,p\,(\tau\,(x\,U\,\tau)))$, và $x\,U\,\tau$ là kết quả rút gọn của $\sigma\,x$. Vậy với $t : \mathcal{P}\mathcal{P}U$ và $p : \mathcal{P}U$,
$$ \sigma\,(\tau\,t)\,p =_\beta t\,(\lambda y{:}U.\,p\,(\tau\,(\sigma\,y))). $$ {#eq:univ-sigma-tau}

Vậy một lớp thuộc $\sigma\,(\tau\,t)$ khi nghịch ảnh của nó qua $\tau \circ \sigma$ thuộc $t$. Trong các tập hợp, không $U$ nào mang được những ánh xạ như vậy. Trong λU⁻, kiểu $\mathcal{P}\mathcal{P}U$ là một kiểu các vị từ, không phải một tập hợp các tập con, và các ánh xạ đó tồn tại.

## Nghịch lý

::: theorem thm:univ-hurkens (Hurkens) {lean="none: thư viện này chỉ có một dạng của lập luận trong chính Lean, chưa có phát biểu về hệ λU⁻"}
Trong λU⁻, với các định nghĩa của @eq:univ-hurkens-defs, các hạng thức
$$ \ell_1 = \lambda p{:}\mathcal{P}U.\,\lambda h_1{:}\Pi x{:}U.\,(\sigma\,x\,p \to p\,x).\,h_1\,\Omega\,(\lambda x{:}U.\,h_1\,(\tau\,(\sigma\,x))) $$
$$ \ell_2 = \lambda h_0.\,h_0\,\Delta\,(\lambda x{:}U.\,\lambda h_2{:}\sigma\,x\,\Delta.\,\lambda h_3.\,h_3\,\Delta\,h_2\,(\lambda p{:}\mathcal{P}U.\,h_3\,p')) \, (\lambda p{:}\mathcal{P}U.\,h_0\,p'), $$
với $p' = \lambda y{:}U.\,p\,(\tau\,(\sigma\,y))$ và miền của $h_0$ và $h_3$ được cho trong chứng minh, có các kiểu
$$ \ell_1 : \Pi p{:}\mathcal{P}U.\,(\Pi x{:}U.\,\sigma\,x\,p \to p\,x) \to p\,\Omega, \qquad \ell_2 : \neg\,\Pi p{:}\mathcal{P}U.\,(\Pi x{:}U.\,\sigma\,x\,p \to p\,x) \to p\,\Omega. $$
Vậy $\ell_2\,\ell_1 : \bot$ là một hạng thức đóng của λU⁻.
:::

::: proof
Kiểu thứ nhất nói rằng $\Omega$ thuộc mỗi lớp quy nạp. Cho $p$ là một lớp và $h_1$ là một chứng minh rằng nó quy nạp. Khi đó $h_1\,\Omega$ cần một chứng minh của $\sigma\,\Omega\,p$. Theo @eq:univ-sigma-tau, $\sigma\,\Omega\,p$ β-bằng $\Pi x{:}U.\,\sigma\,x\,p' \to p'\,x$, điều này nói rằng $p'$ quy nạp. Vậy ta lấy $x : U$ và một chứng minh $h$ của $\sigma\,x\,p'$, và ta phải chứng minh $p'\,x$, tức là $p\,(\tau\,(\sigma\,x))$. Hạng thức $h_1\,(\tau\,(\sigma\,x))$ chứng minh điều đó từ một chứng minh của $\sigma\,(\tau\,(\sigma\,x))\,p$, mà β-bằng $\sigma\,x\,p'$ theo @eq:univ-sigma-tau với $t = \sigma\,x$. Vậy bản thân $h_1\,(\tau\,(\sigma\,x))$ có kiểu $\sigma\,x\,p' \to p'\,x$, nhờ phép chuyển đổi, và $\ell_1$ định kiểu được.

Với $\ell_2$, cho $h_0$ là một chứng minh rằng $\Omega$ thuộc mỗi lớp quy nạp. Trước hết, $\Delta$ là quy nạp. Cho $x : U$ và $h_2 : \sigma\,x\,\Delta$, và cho $h_3 : \Pi p{:}\mathcal{P}U.\,\sigma\,x\,p \to p\,(\tau\,(\sigma\,x))$; ta suy ra $\bot$, và điều này chứng minh $\Delta\,x$. Hạng thức $h_3\,\Delta\,h_2$ chứng minh $\Delta\,(\tau\,(\sigma\,x))$, một phủ định, nên nó cần một chứng minh rằng $\sigma\,(\tau\,(\sigma\,x))\,p$ kéo theo $p\,(\tau\,(\sigma\,(\tau\,(\sigma\,x))))$ với mọi $p$. Theo @eq:univ-sigma-tau, giả thiết là $\sigma\,x\,p'$, và $h_3\,p'$ gửi nó tới $p'\,(\tau\,(\sigma\,x))$, chính là kết luận. Vậy $h_0\,\Delta\,(\dots)$ chứng minh $\Delta\,\Omega$, tức là $\neg\,\Pi p.\,\sigma\,\Omega\,p \to p\,(\tau\,(\sigma\,\Omega))$. Cuối cùng, với mỗi $p$, một chứng minh của $\sigma\,\Omega\,p$ nói rằng $p'$ quy nạp, theo @eq:univ-sigma-tau, và $h_0\,p'$ biến nó thành $p'\,\Omega = p\,(\tau\,(\sigma\,\Omega))$. Đây là lập luận mà $\Delta\,\Omega$ bác bỏ, và $\ell_2$ định kiểu được. Mỗi bước chỉ dùng các quy tắc của λU⁻ và phép chuyển đổi theo β.
:::

Theo cách đọc ở trên, $\Omega$ bị chặn dưới tốt, vì nó thuộc mỗi lớp quy nạp, và chứng minh của $\ell_2$ cho thấy $\tau\,(\sigma\,\Omega)$ là một phần tử đứng trước của $\Omega$, trong khi $\Delta\,\Omega$ nói rằng nó không phải. Đó là thứ tự của mọi thứ tự bị chặn dưới tốt, một thứ tự bị chặn dưới tốt và nhỏ hơn chính nó, như trong nghịch lý Burali-Forti (@thm:wo-burali-forti). @fig:univ-hurkens vẽ chuỗi các hạng thức.

::: figure fig:univ-hurkens {fig=f7-univ-hurkens width=1.0}
Các bước của nghịch lý Hurkens dưới dạng một chuỗi các hạng thức. Từ bên trái: vũ trụ $U$ cùng các ánh xạ $\tau$ và $\sigma$, phương trình $\sigma\,(\tau\,t)\,p = t\,(\lambda y.\,p\,(\tau\,(\sigma\,y)))$, rồi điểm $\Omega$ và lớp $\Delta$. Hai hộp bên dưới cho $\ell_1$, “$\Omega$ thuộc mọi lớp quy nạp”, và $\ell_2$, “điều này sai”; cả hai đều dùng phương trình, được vẽ bằng các mũi tên nét đứt. Chuỗi kết thúc ở $\ell_2\,\ell_1 : \bot$.
:::

::: theorem thm:univ-girard (Girard) {lean="none: hạng thức đóng của nghịch lý trong một hệ kiểu thuần túy và chứng minh kiểu của nó đều dài"}
Cho một hệ kiểu thuần có một loại $s$ với tiên đề $s : s$ và quy tắc $(s, s)$. Khi đó kiểu $\Pi q{:}s.\,q$ có một hạng thức đóng, nên trong mọi ngữ cảnh, mỗi kiểu $A : s$ đều có một hạng thức. Trong λ*, hạng thức này không có dạng chuẩn tắc.
:::

::: proof
Gửi mỗi loại $*$, $\square$ và $\triangle$ tới $s$. Ánh xạ này gửi các tiên đề và quy tắc của λU⁻ tới tiên đề $s : s$ và quy tắc $(s, s)$. Một phép suy dẫn trong λU⁻ trở thành một phép suy dẫn trong hệ mới, từng bước một, vì mỗi quy tắc của @def:dept-pts đi tới cùng quy tắc đó. Vậy ảnh của $\ell_2\,\ell_1$ có kiểu $\Pi q{:}s.\,q$, và khi áp dụng vào $A$ nó cho một hạng thức của $A$.

Giả sử hạng thức đó có một dạng chuẩn tắc $n$ trong λ*. Theo tính bảo toàn kiểu qua rút gọn (@thm:dept-subject-reduction), $\vdash n : \Pi q{:}*.\,q$. Một phép áp dụng chuẩn tắc có một biến, một loại hoặc một kiểu Π ở đầu. Trong một hạng thức có kiểu, đầu không phải là một loại hay một kiểu Π, vì kiểu của nó là một loại, mà một loại không β-bằng một kiểu Π theo định lý Church-Rosser. Vậy một hạng thức chuẩn tắc đóng có kiểu là một loại, một kiểu Π hoặc một phép trừu tượng hóa. Một loại và một kiểu Π có kiểu là một loại, còn $\Pi q{:}*.\,q$ là một hạng thức chuẩn tắc không phải là một loại. Theo định lý Church-Rosser (@thm:ulc-church-rosser), các hạng thức chuẩn tắc khác nhau không β-bằng nhau, nên $n = \lambda q{:}B.\,m$. Bổ đề sinh và tính đơn ánh của Π (@lem:dept-pts-basic) cho $q : * \vdash m : q$ với $m$ chuẩn tắc. Một lần nữa, $m$ không phải là một loại, một kiểu Π hay một phép trừu tượng hóa, vì kiểu của những hạng thức này là các loại hoặc các kiểu Π. Vậy $m$ là một biến kèm các đối số, theo nhận xét ở trên, và biến duy nhất là $q$, mà kiểu $*$ của nó không phải là một kiểu Π. Vậy $m = q$, và kiểu $*$ của nó không β-bằng $q$. Đây là một mâu thuẫn.
:::

## Chạy nghịch lý

Bộ kiểm tra của Chương 7, `examples/F7/dept`, nhận các loại, các tiên đề và các quy tắc của một hệ như dữ liệu (@alg:dept-pts). Với một loại `*` và tiên đề `* : *`, nó là λ*, và với ba loại, nó là λU⁻. `univ` viết ra các định nghĩa của @eq:univ-hurkens-defs, định kiểu kết quả, và rút gọn nó theo thứ tự chuẩn tắc với một giới hạn trên số bước.

::: algorithm alg:univ-hurkens (Hạng thức của Hurkens với Type : Type) {lean="none: thuật toán chạy phép rút gọn của hạng thức Hurkens, mà Lean không viết thành một hạng thức"}
Đầu vào: một giới hạn $N$ trên số bước và một bước nhảy $K$ cho vết. Đầu ra: các kiểu của hạng thức, kích thước của hạng thức sau mỗi $K$ bước, và cách lần chạy kết thúc.

1. Khai triển các định nghĩa thành một hạng thức đóng $P$.
2. Suy ra kiểu của $P$ bằng @alg:dept-pts trong λ* và trong λU⁻, và thử nó trong phép tính các cấu trúc.
3. Co redex β ngoài cùng bên trái của $P$, nhiều nhất $N$ lần. Sau mỗi $K$ bước, in ra số nút của $P$.
4. Dừng tại một dạng chuẩn tắc, hoặc sau $N$ bước.
:::

Các bước 3 và 4 là vòng lặp của `Hurkens`, trong đó `Step` co một redex:

```go file=examples/F7/univ/hurkens.go region=univ-hurkens
for n := 1; n <= limit; n++ {
    u, ok := Step(t)
    if !ok {
        return append(out, fmt.Sprintf("normal form after %d steps", n-1))
    }
    t = u
    if n%report == 0 {
        out = append(out, fmt.Sprintf("step %d: size %d", n, Size(t)))
    }
}
return append(out, fmt.Sprintf("no normal form within %d steps", limit))
```

`univ -hurkens 20000 -every 1000` bắt đầu bằng

```text
λ*: paradox : Π(q : *). q (size 2553)
λU⁻: paradox : Π(q : Type0). q
λC: Π(X : *). (((X → *) → *) → X) → (X → *) → * does not fit *
step 1000: size 19175
step 2000: size 26083
```

và kết thúc với `step 20000: size 79239` và `no normal form within 20000 steps`. Trong λU⁻, chương trình viết `Type0`, `Type1` và `Type2` cho $*$, $\square$ và $\triangle$. Phép tính các cấu trúc bác bỏ hạng thức tại chỗ $\sigma$ áp dụng $s : U$ vào chính $U$: ở đó $X$ chạy trên các kiểu của $*$, còn $U$ là một kind. @fig:univ-loop vẽ đồ thị của lần chạy. Theo @thm:univ-girard, không giới hạn nào là đủ.

::: figure fig:univ-loop {fig=f7-univ-loop width=1.0}
Lần chạy của bộ kiểm tra với `* : *` trên hạng thức của Hurkens. Các trục cho số bước β và số nút của hạng thức, sau mỗi 1000 bước. Kích thước bắt đầu ở 2553 và đạt 79239 tại giới hạn, với vài lần giảm nhỏ trên đường đi. Một hộp ở góc dưới bên phải ghi lại rằng hạng thức định kiểu được trong λ* và trong λU⁻, và thất bại trong phép tính các cấu trúc.
:::

## Một dạng bên trong Lean

Lean không có kiểu của mọi kiểu, nhưng một vũ trụ kiểu Tarski (@sec:univ-hierarchy) có thể đóng vai trò đó. Giả sử một kiểu `V : Type` chứa một mã của mỗi kiểu của `Type`, với một phép giải mã `El` và các ánh xạ `enc` và `dec` là nghịch đảo của nhau ở một phía. Khi đó chứng minh của @thm:univ-hurkens vẫn đi qua với `El (code A)` thay cho `A`, và nó chứng minh mệnh đề

```lean
def HurkensStatement : Prop :=
  ∀ (V : Type) (El : V → Type) (code : Type → V)
    (enc : ∀ A, A → El (code A)) (dec : ∀ A, El (code A) → A),
    (∀ A a, dec A (enc A a) = a) → False
```

Chứng minh trong Lean lấy `UT := ∀ X : V, (P (P (El X)) → El X) → P (P (El X))` với `P X := X → Prop`, và đặt `U := El (code UT)`. Khi đó phương trình @eq:univ-sigma-tau là một phép viết lại bằng `h`, và phần còn lại đi theo chứng minh ở trên. Lean 4.36.0 chấp nhận nó, và `#print axioms` báo rằng nó không phụ thuộc vào tiên đề nào. Vậy không kiểu nào của `Type` có thể chứa mã của mọi kiểu của `Type`.

::: check chk:univ-girard-paradox
1. Trong λ*, kiểu của $\Pi q{:}*.\,q$ là gì? Vì sao một hạng thức đóng của kiểu này cho một hạng thức của mỗi kiểu $A : *$?
2. Phép tính các cấu trúc thiếu quy tắc nào của λU⁻, và kiểu nào trong hạng thức của Hurkens cần đến quy tắc đó?
:::
