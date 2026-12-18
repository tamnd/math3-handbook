---
title: Hàm như các quy tắc
source: content/F7-type-theory/01-untyped-lambda/01-ulc-rules.md
source_hash: "a7857521"
translator: agent
reviewed_by: ""
---

F1 đã định nghĩa một hàm là một tập các cặp, đồ thị của nó (@def:function). Trong công việc hằng ngày, một hàm thường là một quy tắc hơn: “bình phương rồi cộng một”. Mục này giới thiệu ký hiệu của Church cho một hàm được cho bởi một quy tắc, và ý tưởng rằng một hàm nhiều đối số là một hàm một đối số có các giá trị là các hàm.

## Hàm và giá trị của nó

Toán học viết $x^2 + 1$ cho cả hàm lẫn giá trị của nó tại $x$. Câu “$x^2 + 1$ là hàm tăng” nói về hàm, còn câu “$x^2 + 1$ là dương” nói về mỗi giá trị. Ký hiệu $x \mapsto x^2 + 1$ tách hai thứ đó ra, và Church viết nó là

$$ \lambda x.\, x^2 + 1 $$ {#eq:ulc-lambda}

trong một bài báo năm 1932 về nền tảng của logic [@church1932]. Hạng thức $\lambda x.M$ là hàm có giá trị tại $x$ là $M$, và biến $x$ bị $\lambda$ ràng buộc, như $x$ của $\forall x$ bị lượng từ ràng buộc (@sec:for-all-there-exists). Phép áp dụng một hàm $F$ cho một đối số $A$ được viết là $F A$, không có ngoặc quanh $A$. Áp dụng @eq:ulc-lambda cho $3$ cho hạng thức $(\lambda x.\, x^2 + 1)\, 3$, và quy tắc tính toán đặt $3$ vào chỗ của $x$ trong thân:

$$ (\lambda x.\, x^2 + 1)\, 3 \;\to\; 3^2 + 1. $$

Một quy tắc này, gọi là β, là toàn bộ việc tính toán của phép tính λ. F4 đã dùng nó trong mọi chương: `fun x => x ^ 2 + 1` là ký hiệu của Lean cho @eq:ulc-lambda, và `(fun x => x ^ 2 + 1) 3` tính ra `10` (@sec:typ-functions).

## Hàm nhiều đối số

Một hàm hai đối số, như $(x, y) \mapsto x - y$, không cần ký hiệu mới. Hãy nhận đối số thứ nhất và trả lại một hàm của đối số thứ hai:

$$ \lambda x.\, \lambda y.\, x - y. $$

Áp dụng cho $5$, hạng thức này cho $\lambda y.\, 5 - y$, hàm lấy $5$ trừ đi đối số; áp dụng cho $5$ rồi cho $2$, nó cho $5 - 2$. Phép áp dụng $F\,5\,2$ được đọc là $(F\,5)\,2$. Cách làm này gọi là currying, theo tên Curry, người đã dùng nó trong mọi công trình của ông về các tổ hợp tử [@curry1958]. Vậy các hàm một đối số là đủ, và phép tính λ chỉ có các hàm đó. Lean cũng làm như vậy. Kiểu `Nat → Nat → Nat` của nó là `Nat → (Nat → Nat)`, và một hàm hai đối số là một hàm trả về một hàm. Áp dụng cho `5`, hàm `fun x y => x - y` cho một hàm có kiểu `Nat → Nat`, và áp dụng cho `5` và `2`, nó cho `3`.

```lean
#check fun (x y : Nat) => x - y
#check (fun (x y : Nat) => x - y) 5
#reduce (fun (x y : Nat) => x - y) 5 2
```

```text
fun x y => x - y : Nat → Nat → Nat
(fun x y => x - y) 5 : Nat → Nat
3
```

## Chỉ có quy tắc, không gì khác

Phép tính của Church đi xa hơn các ví dụ trên một bước: nó bỏ các số, dấu $+$ và dấu $-$, và chỉ giữ lại các biến, phép áp dụng và $\lambda$. Phép tính thuần không có hạng thức nào khác. Khi đó mỗi hạng thức là một hàm, và mỗi hạng thức có thể được áp dụng cho mỗi hạng thức, kể cả cho chính nó: $\lambda x.\, x x$ áp dụng đối số của nó cho chính đối số đó. Khi không có kiểu nào nói cái gì được áp dụng cho cái gì, một hạng thức có thể tính mãi mãi, và @sec:ulc-beta-eta đưa ra ví dụ ngắn nhất. Chương 2 thêm các kiểu, các kiểu này cấm $x x$, và phần còn lại của tập sách xây dựng trên chúng cho tới lý thuyết kiểu của Lean. Phép tính không định kiểu đi trước vì mọi phép tính có kiểu của tập sách đều có các hạng thức của nó và quy tắc β của nó, và vì các định lý của nó về phép thế và phép rút gọn đều đúng, với cùng các chứng minh, trong tất cả các phép tính đó.

::: check chk:ulc-rules
1. Hãy viết hàm $x \mapsto 2x + 1$ bằng ký hiệu λ, áp dụng nó cho $4$, và thực hiện bước β.
2. Hãy viết hàm $(x, y, z) \mapsto x + y z$ như một hàm nhận từng đối số một.
3. $(\lambda x.\, \lambda y.\, x - y)\, 5$ là gì sau một bước β, và hàm mà nó biểu thị là hàm nào?
:::
