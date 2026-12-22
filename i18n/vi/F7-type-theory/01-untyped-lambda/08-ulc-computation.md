---
title: "Liên kết: tính toán"
source: content/F7-type-theory/01-untyped-lambda/08-ulc-computation.md
source_hash: "3f354991"
translator: agent
reviewed_by: ""
---

Mục này gặp F5, cuốn sách dùng phép tính λ như một mô hình tính toán trong Chương 5 của nó. Mục giải thích vì sao một phép tính tính được mọi thứ không thể làm một logic, và do đó vì sao chương tiếp theo thêm các kiểu. Các chương sau không phụ thuộc vào mục này.

## Tính toán {#sec:ulc-link-f5 link=F5}

Các số có thể được mã hóa thành các hạng thức. Viết $f^n x$ cho $f(f(\cdots(f x)\cdots))$ với $n$ bản sao của $f$, sao cho $f^0 x = x$. Số Church của $n$ là hạng thức $\overline{n} = \lambda f.\lambda x.f^n x$, hạng thức áp dụng một hàm $n$ lần. Vậy $\overline{0} = \lambda f.\lambda x.x$, $\overline{1} = \lambda f.\lambda x.f x$ và $\overline{2} = \lambda f.\lambda x.f(f x)$. Khi đó số học là một tập các hạng thức. Hàm kế tiếp $\lambda n.\lambda f.\lambda x.f(n f x)$ áp dụng $f$ thêm một lần so với $n$, và hàng 19 của bảng trong @sec:ulc-strategies cho thấy nó gửi $\overline{1}$ tới $\overline{2}$ trong ba bước. Hạng thức $\overline{m}\,\overline{n}$ áp dụng hàm “áp dụng $f$ $n$ lần” $m$ lần, nên nó tính $\overline{n^m}$. Hàng 9 là trường hợp $\overline{2}\,\overline{2}$: thứ tự chuẩn tắc đạt tới $\lambda x.\lambda x'.x(x(x(x x')))$, chính là $\overline{4}$ với các tên ràng buộc khác.

Một chương trình cũng cần các vòng lặp, và phép tính λ có được chúng từ việc tự áp dụng. Cho $W = \lambda x.f(x x)$. Khi đó $Y f \to_\beta W W \to_\beta f(W W)$, và $f(Y f) \to_\beta f(W W)$, nên
$$ Y f =_\beta f(Y f). $$
Vậy $Y f$ là một điểm bất động của $f$, với mọi hạng thức $f$. Với $Y$, một hàm có thể gọi chính nó, như trong một [[recursive-definition|định nghĩa đệ quy]]. Hạng thức $Y f$ không có dạng chuẩn tắc khi $f$ là một biến (hàng 16 của bảng): mỗi bước của thứ tự chuẩn tắc sau bước đầu tiên tạo thêm một bản sao của $f$.

Một hàm bộ phận trên các số tự nhiên là λ-định nghĩa được nếu có một hạng thức $F$ làm được hai việc. Hạng thức đó gửi mỗi $\overline{n}$ tới số Church của giá trị tại $n$ ở chỗ hàm xác định, và tới một hạng thức không có dạng chuẩn tắc ở chỗ hàm không xác định. Church đề xuất rằng các hàm λ-định nghĩa được đúng là các hàm có thể tính bằng một thuật toán [@church1936a], và Turing chỉ ra rằng chúng là các hàm mà các máy của ông tính được [@turing1937]. F5 chứng minh trong Chương 5 của nó rằng các hàm λ-định nghĩa được là các [[computable-function|hàm tính được]] của Chương 1 của nó.

Điều này có hai hệ quả cho chương này. Thứ nhất, vì một số hàm tính được là bộ phận, một số hạng thức không có dạng chuẩn tắc, như $\Omega$ đã cho thấy trong @prop:ulc-omega. Thứ hai, không có thuật toán nào quyết định một hạng thức có dạng chuẩn tắc hay không [@church1936a], nên không có điều kiện đơn giản nào trên các hạng thức không định kiểu tách riêng được các hạng thức dừng.

Với logic, điều này là chí mạng. Church dự định phép tính năm 1932 của ông làm nền tảng cho logic, trong đó các công thức là các hạng thức [@church1932]. Các điểm bất động như $Y f$ cho phép một công thức nói về chính nó, và Kleene và Rosser đã chứng minh rằng các hệ logic của Church và của Curry là mâu thuẫn [@kleenerosser1935]. Cái còn lại là phần của phép tính không có logic, chủ đề của chương này, phần này phi mâu thuẫn theo nghĩa của phần 3 của @prop:ulc-unique-normal-form.

Cách chữa là gán cho mỗi hạng thức một kiểu, và chỉ cho phép $M N$ khi kiểu của $N$ khớp với kiểu của $M$. Khi đó $x x$ không có kiểu, vì $x$ sẽ cần cùng lúc một kiểu $A$ và một kiểu $A \to B$. Chương tiếp theo định nghĩa phép tính λ có kiểu đơn giản và chứng minh rằng mọi hạng thức có kiểu đều chuẩn hóa mạnh. Lean có kiểu theo cách này, và nó từ chối hạng thức $\lambda x.x x$:

```lean
#check fun x => x x
```

```text
D.lean:1:16: error: Function expected at
  x
but this term has type
  ?m.1

Note: Expected a function because this term is being applied to the argument
  x
fun x => ?m.3 : (x : ?m.1) → ?m.4 x
```

Lean gán cho $x$ một kiểu chưa biết `?m.1`, thấy rằng `x` được áp dụng cho một đối số trong khi kiểu của nó không phải là một kiểu hàm, và dừng với một lỗi.
