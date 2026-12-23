---
title: "Hàm đệ quy nguyên thủy đối chiếu với điểm bất động có canh"
source: content/F7-type-theory/09-inductive-constructions/04-cic-recursion.md
source_hash: "1c910cdc"
translator: agent
reviewed_by: ""
---

Lean và Coq đưa ra hai câu trả lời cho cùng một câu hỏi: nhân có thể chấp nhận những định nghĩa đệ quy nào? Nhân của Lean chỉ biết các hàm đệ quy nguyên thủy, và phần giao diện (front end) biên dịch mỗi định nghĩa về chúng (@prop:indt-compile). Nhân của Coq có một điểm bất động tổng quát `fix` và một phép so khớp mẫu `match`, và nó chấp nhận một điểm bất động khi các lời gọi đệ quy của nó vượt qua một phép thử cú pháp. Phép cộng, đệ quy trên đối số thứ hai, được viết trong Coq là

```text
fix add (n m : nat) {struct m} : nat := match m with O => n | S k => S (add n k) end
```

với lời gọi `add n k` trên `k`, một phần của `m`.

::: definition def:cic-guard (Điều kiện canh) {lean="none: các hạng thức trong Lean không có điểm bất động và không có match"}
Lấy một điểm bất động $\mathrm{fix}\,f\,(x_1 : A_1) \cdots (x_k : A_k) : B := t$ với đối số đệ quy $x_i$, trong đó $A_i$ là một kiểu quy nạp $T\,\vec{p}$. Lấy một nhánh của một `match` trên $x_i$ hoặc trên một hạng thức nhỏ hơn $x_i$ về mặt cấu trúc. Một biến được gắn với một đối số đệ quy trong nhánh đó nhỏ hơn $x_i$ về mặt cấu trúc, và biến như vậy áp dụng vào các đối số cũng thế. Điểm bất động thỏa mãn **điều kiện canh** khi mỗi lần xuất hiện của $f$ trong $t$ được áp dụng vào ít nhất $i$ đối số, và đối số thứ $i$ của nó nhỏ hơn $x_i$ về mặt cấu trúc. Điểm bất động bước tới thân của nó, với $f$ được thay bằng chính điểm bất động, chỉ khi đối số thứ $i$ của nó là một hàm tạo áp dụng vào các đối số.
:::

Một điểm bất động có thể mở ra bất cứ lúc nào thì sẽ mở ra mãi không dừng, ngay cả khi có canh. Với hạn chế trên, mỗi lần mở ra được theo sau bởi một `match` trên một hàm tạo, và các lời gọi đệ quy trong kết quả là trên các phần của hàm tạo đó. @fig:cic-guard cho thấy một điểm bất động vượt qua và một điểm bất động không vượt qua.

::: figure fig:cic-guard {fig=f7-cic-guard width=1.0}
Hai điểm bất động trên `nat`. Ở trên, `add` gọi chính nó trên `k`, biến mà `match` trên `m` gắn trong nhánh `S k`, nên lời gọi vượt qua phép canh. Ở dưới, `f` gọi chính nó trên `S k`, vốn không phải là một phần của `m`, và nhân từ chối nó. Nếu không có phép canh, `f 1` sẽ mở ra mãi mãi.
:::

::: proposition prop:cic-recursor-guard (Hàm đệ quy nguyên thủy và điểm bất động có canh) {lean="none: các hạng thức trong Lean không có điểm bất động và không có match"}
1. Với mỗi kiểu quy nạp chấp nhận được $T$ không có chỉ số, $T.\mathrm{rec}$ định nghĩa được bằng một điểm bất động có canh và một `match`, và các quy tắc ι của nó đúng theo chuyển đổi.
2. Ngược lại, mỗi điểm bất động thỏa mãn điều kiện canh của Giménez đều viết được bằng các hàm đệ quy nguyên thủy [@gimenez1995].
:::

::: proof
Phần 1. Đặt
$$ R = \lambda \vec{p}\,M\,\vec{f}.\,\mathrm{fix}\,r\,(t : T\,\vec{p}) : M\,t := \mathrm{match}\,t\,\mathrm{with}\,\big(c_j\,\vec{a} \Rightarrow f_j\,\vec{a}\,h_{l_1} \cdots h_{l_q}\big)_j, \qquad h_l = \lambda \vec{y}.\,r\,(a_l\,\vec{y}). $$
Mỗi lời gọi đệ quy là trên $a_l\,\vec{y}$, một biến được gắn với một đối số đệ quy trong một nhánh của `match` trên $t$, áp dụng vào các đối số, nên điểm bất động có canh. Trên $c_j\,\vec{a}$, điểm bất động bước tới thân của nó, và `match` chọn nhánh của $c_j$. Điều này cho $f_j\,\vec{a}\,h_{l_1} \cdots h_{l_q}$ với $h_l = \lambda \vec{y}.\,R\,\vec{p}\,M\,\vec{f}\,(a_l\,\vec{y})$, chính là vế phải của quy tắc ι trong @def:indt-recursor. Phần 2 là định lý của [@gimenez1995], được phát biểu ở đây mà không chứng minh. Phép dịch của nó xây dựng, như `brecOn` làm trong @prop:indt-compile, một bảng các giá trị tại mọi phần của đối số, và đọc mỗi lời gọi đệ quy từ bảng.
:::

Giménez cũng chỉ ra rằng các điều kiện canh được đề xuất cho lý thuyết kiểu của Martin-Löf không đủ cho phép tính các cấu trúc, và đã sửa đổi chúng [@gimenez1995]. Cả hai cách tiếp cận đều giữ được tính chuẩn hóa, vì những lý do khác nhau. Một hàm đệ quy nguyên thủy là một hằng với các quy tắc ι cố định, nên một chứng minh tính chuẩn hóa xử lý nó một lần, như trong định lý của Werner. Một điểm bất động là một hạng thức mới mỗi lần, và phép canh là một phép thử trên cú pháp, nên một định nghĩa vượt qua ở một dạng có thể không vượt qua ở một dạng bằng nó theo chuyển đổi. Điểm bất động cho phép các mẫu lồng nhau và các lời gọi qua những hàm khác, như `List.map` trên một kiểu lồng. Hàm đệ quy nguyên thủy giữ cho nhân nhỏ, và phần giao diện phải sinh ra các hạng thức `brecOn` hoặc `WellFounded.fix`. Lean chọn cách này, để có một danh sách ngắn các quy tắc cần tin cậy.
