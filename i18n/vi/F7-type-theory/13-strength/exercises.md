---
title: Bài tập
source: content/F7-type-theory/13-strength/exercises.md
source_hash: "20a47ebc"
translator: agent
reviewed_by: ""
---

::: exercise exr:tstr-two-sets {level=1}
Cho $X = \{0, 1\}$. Hãy liệt kê các phần tử của $[\![o \to o]\!]$ và của $[\![o \times o]\!]$, và đếm số phần tử của $[\![(o \to o) \times o]\!]$ và của $[\![o \to o + o]\!]$ (@sec:tstr-set-model).
:::

::: exercise exr:tstr-stuck-double {level=1}
Hãy chạy @alg:tstr-canonical bằng tay trên `double (choice Nat (Nonempty.intro Nat 1))`. Vòng nào dừng lại, thuật toán đếm được bao nhiêu `Nat.succ`, và hằng nào chặn nó lại?
:::

::: exercise exr:tstr-stronger {level=1}
Với mỗi cặp, hãy nói lý thuyết nào mạnh hơn, hoặc nói rằng hai lý thuyết phi mâu thuẫn ngang nhau. Hãy nêu tên kết quả mà bạn dùng. Các cặp là số học Peano và $\mathsf{PA}_2$; ZFC và $\mathsf{ZFC}_1$; ZFC và Lean; $\mathsf{ZFC}_1$ và $\mathrm{CIC}_3$.
:::

::: exercise exr:tstr-count-functionals {level=2}
Trên $X = \{0, 1\}$, hãy đếm số phần tử của $[\![(o \to o) \to o]\!]$ và của $[\![(o \to o) \to o \to o]\!]$. Bao nhiêu trong 256 phần tử của tập thứ hai là giá trị của các hạng thức đóng có kiểu $N$ của Chương 2? Hãy kiểm tra các số đếm bằng `tstr -card`.
:::

::: exercise exr:tstr-canonicity-bool {level=2}
Hãy chứng minh tính chính tắc cho `Bool` trong phép tính của @thm:cic-sn không có tiên đề: mỗi hạng thức đóng $t : \mathrm{Bool}$ bằng nhau theo định nghĩa với đúng một trong hai hạng thức $\mathrm{Bool.true}$ và $\mathrm{Bool.false}$.
:::

::: exercise exr:tstr-propext-model {level=2}
Hãy chứng tỏ rằng kiểu `∀ a b : Prop, (a ↔ b) → a = b` của `propext` có giá trị $\{\emptyset\}$ trong mô hình tập hợp. Sau đó hãy chứng tỏ rằng `∀ a : Prop, a = True ∨ a = False` cũng có một phần tử trong mô hình.
:::

::: exercise exr:tstr-uip-model {level=2}
Lấy lý thuyết kiểu Martin-Löf với các kiểu đồng nhất trong `Type`, không có tính không phân biệt chứng minh, như trong Chương 11. Trong mô hình tập hợp của nó, hãy đọc $\mathrm{Id}_A(a, b)$ là $\{\emptyset\}$ nếu $a = b$ và là $\emptyset$ trong trường hợp ngược lại. Hãy chứng tỏ rằng UIP có một phần tử trong mô hình này, và suy ra rằng phủ định của UIP không có chứng minh. Cùng với @thm:idty-hofmann-streicher, điều này nói gì về UIP?
:::

::: exercise exr:tstr-separate-k3 {level=2}
Theo @prop:tstr-finite-model, trên $X = \{0, 1, 2\}$, những cặp chữ số $\overline{m}, \overline{n}$ nào với $m < n \le 10$ có cùng giá trị? Với $\overline{2}$ và $\overline{8}$, hãy kiểm tra quy tắc trên chu trình độ dài 3 và trên hàm $x \mapsto \min(x + 1, 2)$.
:::

::: exercise exr:tstr-existence {level=2}
Trong phép tính của @thm:cic-sn có `Exists` và `Eq`, gọi $p$ là một chứng minh đóng của $\exists n : \mathrm{Nat},\ \mathrm{Nat.add}\,n\,n = \underline{6}$. Hãy giải thích một chương trình tìm nhân chứng như thế nào, và nhân chứng đó là gì. Vì sao cách này thất bại với một chứng minh dùng `Classical.choice`?
:::

::: exercise exr:tstr-sound-compute {level=2 compute=true}
Hãy chạy mô hình tập hợp hữu hạn trên mọi hạng thức có kiểu của Chương 2 trong `tstr.Terms`, với $k = 1, 2, 3$, và kiểm tra rằng mỗi hạng thức và dạng chuẩn tắc của nó nhận các giá trị bằng nhau. Sau đó hãy tìm hai hạng thức có các dạng chuẩn tắc khác nhau nhưng nhận cùng một giá trị tại $k = 2$, và kiểm tra rằng @prop:tstr-finite-model dự đoán được điều đó.
:::

::: exercise exr:tstr-lean-zfset {level=2 lean=true}
Trong Lean với Mathlib, hãy chạy `#check ZFSet` và `#check @Cardinal.IsInaccessible.univ`. Hãy đọc các cấp vũ trụ trong đầu ra: `ZFSet.{u}` nằm trong vũ trụ nào, và định lý nói bản số nào là không đạt tới được? Hãy chứng minh bằng Mathlib rằng `Cardinal.univ.{0, 1}` là không đạt tới được và là bản số của `Cardinal.{0}`, và liên hệ nó với $\kappa_0$ của @fig:tstr-universes.
:::

::: lean exr:tstr-lean-zfset
:::

::: exercise exr:tstr-system-t {level=3}
Trong Hệ T của Gödel ở @exr:stlc-tait1967, hãy chứng minh rằng mỗi hạng thức chuẩn tắc đóng có kiểu $\mathbb{N}$ là một chữ số $S(\cdots(S\,0))$. Cùng với tính chuẩn hóa của Hệ T, hãy suy ra tính chính tắc cho Hệ T. Sau đó hãy giải thích vì sao số học Peano chứng minh được, với mỗi hạng thức đóng có kiểu $\mathbb{N}$, rằng hạng thức đó rút gọn về một chữ số, nhưng không chứng minh được điều này cho mọi hạng thức đóng cùng một lúc (@thm:indt-system-t-pa).
:::

::: exercise exr:tstr-set-model-sums {level=3}
Hãy mở rộng @thm:tstr-set-model cho các tích và các tổng. Hãy định nghĩa giá trị của $\langle M, N \rangle$, $\mathrm{fst}\,M$, $\mathrm{snd}\,M$, $\mathrm{inl}\,M$, $\mathrm{inr}\,M$ và $\mathrm{case}$, và chứng minh rằng mỗi quy tắc β bảo toàn giá trị.
:::

::: exercise exr:tstr-em-model {level=3}
Hãy chứng tỏ trực tiếp rằng `∀ p : Prop, p ∨ ¬p` có một phần tử trong mô hình tập hợp, không dùng @prop:tstr-axioms-sound. Hãy giải thích vì sao điều này phù hợp với định lý Diaconescu (@thm:lkern-diaconescu) và các tiên đề của mô hình.
:::

::: exercise exr:tstr-quot-stuck {level=3}
Gọi `r : Bool → Bool → Prop` là quan hệ đúng với mọi cặp, và `h := Quot.sound (r := r) trivial : Quot.mk r true = Quot.mk r false`. Hãy chứng tỏ rằng `@Eq.rec _ (Quot.mk r true) (fun _ _ => Nat) 5 _ h` là một hạng thức đóng có kiểu `Nat` không bằng nhau theo định nghĩa với chữ số nào, như trong @prop:tstr-choice-breaks-canonicity.
:::

::: exercise exr:tstr-infinite-faithful {level=3}
Hãy chứng tỏ rằng trong mô hình trên một tập vô hạn $X$, các chữ số khác nhau $\overline{m} \ne \overline{n}$ có các giá trị khác nhau. Sau đó, hãy dùng @prop:tstr-finite-model để chứng tỏ rằng hai hạng thức đóng có kiểu $N$ có cùng giá trị trên mọi tập hữu hạn $X$ khi và chỉ khi chúng bằng nhau theo βη.
:::

::: exercise exr:tstr-werner1997 {level=4 source=werner1997}
Werner mã hóa một tập hợp thành một hạng thức của kiểu quy nạp `Set` với hàm tạo duy nhất `sup : Π(A : Type). (A → Set) → Set`. Hãy định nghĩa đẳng thức và quan hệ thuộc trên `Set` như trong @sec:tstr-weak, chứng minh rằng đẳng thức là một quan hệ tương đương, và chứng minh các tiên đề ngoại diên, tập rỗng và cặp cho cách mã hóa này.
:::

::: exercise exr:tstr-aczel1978 {level=4 source=aczel1978}
Trong phép diễn giải của Aczel, đặt $\mathrm{en}\,0 = \emptyset$ và $\mathrm{en}\,(n + 1) = \mathrm{en}\,n \cup \{\mathrm{en}\,n\}$, và đặt $\omega = \mathrm{sup}\,\mathrm{Nat}\,\mathrm{en}$. Hãy chứng minh rằng $\omega$ thỏa mãn tiên đề vô hạn: $\emptyset \in \omega$, và $x \cup \{x\} \in \omega$ với mỗi $x \in \omega$. Chứng minh dùng việc `Nat` nằm trong vũ trụ $U$ ở chỗ nào?
:::
