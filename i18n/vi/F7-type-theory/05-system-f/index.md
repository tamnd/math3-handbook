---
title: "Hệ F và tính tham số"
source: content/F7-type-theory/05-system-f/index.md
source_hash: "fa301b4b"
translator: agent
reviewed_by: ""
---

Trong phép tính λ có kiểu đơn giản của Chương 2, hàm đồng nhất trên các giá trị chân lý và hàm đồng nhất trên các số là hai hạng thức, và một chương trình đảo ngược danh sách phải được viết lại cho mỗi kiểu phần tử. Hệ F viết một chương trình như vậy một lần. Nó thêm các biến chạy trên các kiểu, một λ cho chúng và phép áp dụng một hạng thức cho một kiểu. Hàm đồng nhất trở thành một hạng thức duy nhất có kiểu $\forall X.X \to X$, mà ta có thể dùng ở mọi kiểu, kể cả chính kiểu của nó (@fig:sysf-opening).

::: figure fig:sysf-opening {fig=f7-sysf-opening width=1.0}
Một hàm đồng nhất đa hình ở ba kiểu. Hạng thức $\mathrm{id} = \Lambda X.\lambda x{:}X.x$ có kiểu $\forall X.X \to X$ được áp dụng cho các kiểu $\mathrm{Nat}$, $\mathrm{Bool}$ và $\forall X.X \to X$. Mỗi phép áp dụng cho hàm đồng nhất của kiểu đó, và phép thứ ba nhận chính $\mathrm{id}$ làm đối số.
:::

Các giá trị chân lý, các số, các cặp, các tổng và các danh sách trở thành những kiểu được tạo từ $\to$ và $\forall$, và hàm đứng trước, mà Chương 2 đã chứng minh là nằm ngoài tầm với, có một định nghĩa ngắn. Đọc như logic, Hệ F là logic mệnh đề bậc hai, trong đó $\wedge$, $\vee$, $\bot$ và $\exists$ được định nghĩa từ $\to$ và $\forall$. Một kiểu $\forall X.A$ lượng hóa trên mọi kiểu, kể cả chính nó, nên phép tính này mạnh và không có mô hình trong các tập hợp. Ý tưởng cuối cùng là tính tham số của Reynolds. Một hạng thức có kiểu đa hình không thể nhìn vào kiểu mà nó được dùng ở đó, nên kiểu của nó cho ta các định lý về nó; chẳng hạn, mọi hạng thức đóng có kiểu $\forall X.X \to X$ đều là hàm đồng nhất. Gói Go `examples/F7/sysf` kiểm tra các hạng thức của Hệ F, in ra các dẫn xuất của chúng, chuẩn hóa chúng kèm số bước, và kiểm thử định lý miễn phí của danh sách.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các hạng thức của Hệ F và kiểm tra kiểu của chúng, và nói vì sao quy tắc cho $\forall$ có một điều kiện phụ;
- chứng minh tính bảo toàn kiểu qua rút gọn cho Hệ F và liên hệ nó với các hạng thức đã xóa kiểu theo phong cách Curry;
- mã hóa các giá trị chân lý, các số, tích, tổng và danh sách trong Hệ F, và tính toán với chúng, kể cả hàm đứng trước;
- đọc Hệ F như logic mệnh đề bậc hai và định nghĩa các phép nối từ $\to$ và $\forall$;
- giải thích tính phi vị từ, trong Hệ F và trong `Prop` của Lean;
- phát biểu và chứng minh định lý trừu tượng hóa của Reynolds, và suy ra các định lý miễn phí từ các kiểu.

## Kiến thức cần có

Bạn cần Chương 2: các quy tắc định kiểu (@def:stlc-typing), bổ đề thế (@prop:stlc-substitution), tính bảo toàn kiểu qua rút gọn (@thm:stlc-subject-reduction) và các giới hạn của số Church ở một kiểu (@prop:stlc-no-predecessor). Từ Chương 3, bạn cần các hạng thức chứng minh (@def:cuho-proof-term) và tương ứng Curry-Howard (@thm:cuho-curry-howard). Từ Chương 1, bạn cần phép thế (@def:ulc-substitution) và định lý Church-Rosser (@thm:ulc-church-rosser). Từ F4, bạn cần mệnh đề là kiểu (@def:typ-propositions-as-types) và vũ trụ (@def:typ-universe), và từ F1, bạn cần [[relation|quan hệ]]. Mục Liên kết dùng các phép biến đổi tự nhiên từ F6.
