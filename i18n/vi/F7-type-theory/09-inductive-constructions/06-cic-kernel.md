---
title: "Một nhân nhỏ"
source: content/F7-type-theory/09-inductive-constructions/06-cic-kernel.md
source_hash: "ce17c7ff"
translator: agent
reviewed_by: ""
---

Gói Go `examples/F7/cic` kiểm tra phép tính của @def:cic-judgement, với các con số làm cấp vũ trụ. Nó lấy các hạng thức và bộ phân tích cú pháp của `examples/F7/dept`, thêm các hằng, và đọc các khai báo quy nạp bằng bộ phân tích cú pháp của `examples/F7/indt`, đồng thời dùng phép kiểm tra tính dương ngặt của gói đó. Nó viết các hàm đệ quy nguyên thủy với mọi đối số đều tường minh, như nhân của Lean. @fig:cic-kernel cho thấy luồng dữ liệu.

::: figure fig:cic-kernel {fig=f7-cic-kernel width=1.0}
Luồng dữ liệu của nhân. Một khai báo được phân tích cú pháp và được kiểm tra theo @def:cic-inductive, rồi hàm tạo kiểu, các hàm tạo và hàm đệ quy nguyên thủy của nó đi vào môi trường. Một định nghĩa được kiểm tra và đi vào cùng với độ cao của nó. Một phán đoán $t : A$ được kiểm tra bằng suy luận kiểu, vốn gọi phép chuẩn hóa đầu yếu và phép kiểm tra chuyển đổi, và cả hai phép này đều đọc môi trường.
:::

::: algorithm alg:cic-kernel (Một nhân cho phép tính này) {lean="none: nhân trong Lean chỉ phủ một mảnh với các kiểu đơn, không có sort, kiểu Π và phép thử chuyển đổi bằng dạng chuẩn tắc đầu yếu, nên thuật toán của sách chưa được viết bằng Lean"}
Đầu vào: một môi trường hợp lệ $\mathcal{E}$, một ngữ cảnh $\Gamma$ và một hạng thức $t$. Đầu ra: một kiểu của $t$, hoặc quy tắc đầu tiên thất bại, với từng phán đoán được in ra.

1. Nếu $t = \mathrm{Sort}\,u$, trả về $\mathrm{Sort}\,(u+1)$.
2. Nếu $t$ là một biến của $\Gamma$, trả về kiểu của nó. Nếu $t$ là một hằng của $\mathcal{E}$, in ra và trả về kiểu của nó; một hàm đệ quy nguyên thủy $T.\mathrm{rec}.\{u\}$ nhận kiểu của @def:cic-inductive với động cơ đi vào $\mathrm{Sort}\,u$.
3. Nếu $t = \Pi x{:}A.B$, tìm cấp $u$ của $A$ và cấp $v$ của $B$, với $x : A$ được thêm vào, và trả về $\mathrm{Sort}\,(\mathrm{imax}(u, v))$.
4. Nếu $t = \lambda x{:}A.b$, kiểm tra rằng $A$ có một loại, suy ra kiểu $B$ của $b$ với $x : A$ được thêm vào, và trả về $\Pi x{:}A.B$.
5. Nếu $t = f\,a$, rút gọn kiểu của $f$ bằng @alg:cic-whnf về $\Pi x{:}A.B$, suy ra kiểu $A'$ của $a$, kiểm tra $A' \equiv A$ bằng @alg:cic-defeq, và trả về $B[x := a]$.

Để kiểm tra $t : A$, ta tìm ra rằng $A$ có một loại, suy ra một kiểu của $t$, và kiểm tra rằng kiểu đó chuyển đổi được thành $A$. Để thêm một khai báo, ta kiểm tra năm điều kiện của @def:cic-inductive theo thứ tự. Để thêm một định nghĩa $c : A := d$, ta kiểm tra $d : A$ và cho $c$ độ cao lớn hơn một so với độ cao lớn nhất của một định nghĩa trong $d$.
:::

Bước 5 là chỗ duy nhất mà nhân so sánh các kiểu, trong vùng `cic-infer-app` của `kernel.go`.

::: algorithm alg:cic-whnf (Dạng chuẩn tắc đầu yếu)
Đầu vào: một hạng thức $t$. Đầu ra: một hạng thức $t'$ với $t \twoheadrightarrow t'$ mà đầu của nó không phải là một redex, cùng danh sách các bước.

1. Tách $t$ thành đầu $h$ và các đối số $a_1, \dots, a_n$ của nó.
2. Nếu $h$ là một λ-hạng thức và $n \ge 1$, thực hiện một bước β và quay về bước 1.
3. Nếu $h$ là một định nghĩa, mở nó ra bằng một bước δ và quay về bước 1. Trong biến thể không có δ ở đầu, được @alg:cic-defeq dùng, bỏ qua bước này.
4. Nếu $h$ là $T.\mathrm{rec}$ với đủ đối số, đưa tiền đề chính về dạng chuẩn tắc đầu yếu. Nếu nó là một hàm tạo $c_j$ của $T$ được áp dụng vào tất cả các đối số của nó, thực hiện bước ι của @def:indt-recursor và quay về bước 1.
5. Ngược lại, trả về $t$.
:::

::: lean alg:cic-whnf
:::

::: algorithm alg:cic-defeq (Phép chuyển đổi với các bước được in ra) {lean="none: chỉ câu trả lời có được chứng minh là đúng; việc câu trả lời không nghĩa là các hạng thức không chuyển đổi được cần tính hợp lưu, mà Lean chưa có"}
Đầu vào: hai hạng thức $a$ và $b$. Đầu ra: $a \equiv b$ hay không, và danh sách các bước đã dùng.

1. Nếu $a$ và $b$ bằng nhau sai khác tên của các biến bị buộc, trả về có.
2. Đưa cả hai về dạng chuẩn tắc đầu yếu không có δ ở đầu.
3. Nếu cả hai đầu đều là định nghĩa, mở ra định nghĩa có độ cao lớn hơn, hoặc cả hai nếu các độ cao bằng nhau. Nếu hai đầu là cùng một định nghĩa, trước hết so sánh các đối số từng cái một, và chỉ mở ra nếu việc này thất bại. Nếu chỉ một đầu là định nghĩa, mở nó ra. Quay về bước 2.
4. So sánh các phần: hai loại theo cấp của chúng, hai kiểu Π hay hai λ-hạng thức theo miền và thân của chúng, hai phép áp dụng có cùng một biến hay một hằng ở đầu theo các đối số của chúng. Nếu một vế là một λ-hạng thức $\lambda x{:}A.c$ và vế kia là một hạng thức $f$ không phải λ-hạng thức, so sánh $c$ với $f\,x$; đây là η. Ngược lại, trả lời không.
:::

Mở định nghĩa có độ cao lớn hơn trước là phép rút gọn δ lười của Lean. Với `double 2 ≡ Nat.add 2 2`, trong đó `double n` được định nghĩa là `Nat.add n n`, nhân mở `double` ra, thực hiện một bước β, và khi đó hai vế bằng nhau. Nó in ra các bước `δ double, β` và không bao giờ mở `Nat.add`. Hàm `Conv` trong vùng `cic-conv` của `defeq.go` chạy các bước này.

Môi trường của chương chứa `Nat`, `Bool`, `Eq`, `List`, `Vec`, `TF`, định nghĩa `Nat.add` của @eq:cic-add và `double`. Với `Nat`, nhân in ra

```text
inductive Nat : Type
  constructor Nat.zero : Nat
  constructor Nat.succ : Nat → Nat
  recursor Nat.rec.{1} : Π(motive : Nat → Type). motive 0 → (Π(n : Nat). motive n → motive (Nat.succ n)) → Π(t : Nat). motive t
```

trong đó một chữ số $k$ thay cho `Nat.succ` được áp dụng $k$ lần vào `Nat.zero`. Khi các đối số ẩn được làm cho tường minh và `Sort u` đứng thay cho `Type`, kiểu của `Nat.rec` chính là kiểu mà `#print Nat.rec` cho trong Lean 4.36.0, lệnh này còn liệt kê cả hai quy tắc ι.

::: proposition prop:cic-nat-add (n + 0 = n bằng phép chuyển đổi)
Trong môi trường của chương, $\lambda (n : \mathrm{Nat}).\,\mathrm{Eq.refl}\,\mathrm{Nat}\,n : \Pi (n : \mathrm{Nat}).\,\mathrm{Eq}\,\mathrm{Nat}\,(\mathrm{Nat.add}\,n\,0)\,n$, và nhân chấp nhận nó với vết dưới đây. Nhân từ chối phán đoán có $\mathrm{Nat.add}\,0\,n$ thay cho $\mathrm{Nat.add}\,n\,0$.
:::

::: proof
Nhân in ra, từ phán đoán trong cùng ra ngoài,

```text
      Eq.refl : Π(α : Type). Π(x : α). Eq α x x
      Nat : Type
    Eq.refl Nat : Π(x : Nat). Eq Nat x x
  Eq.refl Nat n : Eq Nat n n
λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat n n
Π(n : Nat). Eq Nat n n ≡ Π(n : Nat). Eq Nat (Nat.add n 0) n by δ Nat.add, β, β, ι Nat.rec
⊢ λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat (Nat.add n 0) n
```

Mỗi dòng là một quy tắc của @def:cic-judgement: const hai lần, app hai lần, λ, và quy tắc chuyển đổi ở cuối, với các bước biện minh cho $\mathrm{Nat.add}\,n\,0 \equiv n$. Với phán đoán thứ hai, kiểu suy ra vẫn như vậy, và phép kiểm tra chuyển đổi đi tới việc so $\mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,0\,(\lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih})\,n$ với $n$. Hạng thức thứ nhất là một hàm đệ quy nguyên thủy có tiền đề chính là biến $n$, nên cả hai đều là dạng chuẩn tắc đầu yếu, với các đầu khác nhau, và phép kiểm tra trả lời không.
:::

::: lean prop:cic-nat-add
:::

@fig:cic-trace vẽ vết này thành một cây. Không có η, hai hạng thức là hai dạng chuẩn tắc phân biệt, nên theo phần 1 của @thm:cic-confluence chúng không chuyển đổi được thành nhau, và phán đoán thứ hai không đúng. Nhân dừng với thông báo `Π(n : Nat). Eq Nat n n ≢ Π(n : Nat). Eq Nat (Nat.add 0 n) n`. Mệnh đề này vẫn đúng, bằng quy nạp: một hạng thức với $\mathrm{Nat.rec}.\{0\}$ và `Eq.rec` chứng minh nó, và nhân chấp nhận hạng thức đó với 65 dòng vết. Trong Lean, `example (n : Nat) : n + 0 = n := rfl` được chấp nhận, còn cùng câu lệnh đó với `0 + n` thất bại với lỗi không khớp kiểu.

::: figure fig:cic-trace {fig=f7-cic-trace width=1.0}
Vết của nhân trên $n + 0 = n$. Cây các phán đoán, đọc từ các lá lên: hai hằng, hai phép áp dụng và một λ. Ở gốc, quy tắc chuyển đổi thay đổi kiểu, với các bước δ, β, β và ι của phép kiểm tra chuyển đổi.
:::

::: proposition prop:cic-kernel-sound (Nhân là đúng đắn) {lean="none: tính đúng đắn chỉ được chứng minh trong Lean cho nhân của một mảnh với các kiểu đơn, và nhân của toàn bộ phép tính chưa có trong Lean"}
Nếu nhân chấp nhận các khai báo của một môi trường $\mathcal{E}$ và sau đó chấp nhận $t : A$, thì $\mathcal{E}$ hợp lệ và $\mathcal{E}; \cdot \vdash t : A$.
:::

::: proof
Trước hết, mỗi bước mà @alg:cic-whnf thực hiện là một bước của $\to$. Mỗi câu trả lời có của @alg:cic-defeq đến từ đẳng thức sai khác tên biến bị buộc, từ các bước của $\to$, từ tính tương đẳng trên các phần, hoặc từ η. Vậy $a \equiv b$ mỗi khi phép kiểm tra nói có. Tiếp theo, bằng quy nạp theo các lời gọi của @alg:cic-kernel, một kiểu $B$ được trả về cho $t$ trong $\Gamma$ cho ta $\mathcal{E}; \Gamma \vdash t : B$. Các ngữ cảnh nảy sinh đều hợp lệ, vì một ràng buộc $x : A$ chỉ được thêm vào sau khi $A$ có một loại. Các bước 1 đến 3 là các quy tắc cho loại, biến, hằng và Π. Ở bước 4, kiểu $B$ của thân là một loại hoặc có một loại, theo việc định kiểu của các kiểu, nên $\Pi x{:}A.B$ có một loại và quy tắc cho λ áp dụng được. Ở bước 5, kiểu của $f$ chuyển đổi thành $\Pi x{:}A.B$, và kiểu của $a$ chuyển đổi thành $A$. Kiểu Π có một loại nhờ tính bảo toàn kiểu qua rút gọn, và hai lần dùng quy tắc chuyển đổi cùng quy tắc cho phép áp dụng cho ta $f\,a : B[x := a]$. Một phép kiểm tra $t : A$ thêm một lần dùng quy tắc chuyển đổi nữa, với loại của $A$ được tìm trước. Về môi trường, mỗi định nghĩa được kiểm tra trước khi nó đi vào. Mỗi khai báo chỉ được chấp nhận khi hàm tạo kiểu và các hàm tạo của nó có loại, khi tính dương ngặt đúng với các tham số đồng nhất, như `indt.Positive` kiểm tra, và khi các cấp thỏa mãn điều kiện 5, nên nó chấp nhận được.
:::

Chiều ngược lại là tính đầy đủ: nhân chấp nhận mọi phán đoán đúng. Nó cần tính chuẩn hóa, để mỗi lời gọi đều kết thúc, và nó không đúng với Lean, như @sec:cic-limits cho thấy.

::: check chk:cic-kernel
1. Nhân in ra những bước nào cho `double 2 ≡ 4`?
2. Vì sao nhân so sánh các đối số trước khi mở ra, khi cả hai đầu là cùng một định nghĩa?
:::
