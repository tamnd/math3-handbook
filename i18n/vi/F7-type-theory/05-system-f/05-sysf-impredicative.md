---
title: "Tính phi vị từ"
source: content/F7-type-theory/05-system-f/05-sysf-impredicative.md
source_hash: "0a9ddc8d"
translator: agent
reviewed_by: ""
---

Một định nghĩa là phi vị từ khi nó lượng hóa trên một tập hợp chứa chính đối tượng mà nó định nghĩa. Russell và Poincaré xem những định nghĩa như vậy là nguồn gốc của các nghịch lý, và lý thuyết kiểu phân nhánh của Russell cấm chúng. Kiểu $\forall X.X \to X$ là phi vị từ: $X$ chạy trên mọi kiểu, và $\forall X.X \to X$ là một trong số đó. Vậy Hệ F cho phép thể hiện $\mathrm{id}\,[\forall X.X \to X]$, và $\mathrm{id}\,[\forall X.X \to X]\,\mathrm{id}$ là một hạng thức có kiểu của $\mathrm{id}$.

Các phép mã hóa của @sec:sysf-encodings dựa vào điều này. Hàm đứng trước dùng số $\overline{n}$, một phần tử của $\mathrm{Nat} = \forall X.(X \to X) \to X \to X$, ở kiểu $\mathrm{Nat} \times \mathrm{Nat}$, kiểu này chứa $\mathrm{Nat}$. Một hệ vị từ, trong đó $\forall X$ chỉ chạy trên các kiểu nhỏ hơn kiểu mà nó định nghĩa, cấm thể hiện này. Cũng chính đặc điểm này làm cho việc chuẩn hóa trở nên khó. Phương pháp của Tait ở Chương 2 định nghĩa các hạng thức khả quy của một kiểu từ các hạng thức khả quy của các thành phần của nó. Nhưng các thành phần của $\forall X.A$ là mọi thể hiện $A[X := B]$ của nó, và một số thể hiện lớn hơn $\forall X.A$. Chương 6 cho thấy Girard đã vượt qua trở ngại này như thế nào.

## Không có mô hình trong tập hợp

Trong phép tính λ có kiểu đơn giản, một kiểu có thể được đọc như một tập hợp: một nguyên tử như một tập hợp bất kỳ, và $A \to B$ như tập hợp mọi hàm từ tập hợp của $A$ tới tập hợp của $B$. Khi đó một hạng thức là một hàm, và các hạng thức β-bằng nhau là cùng một hàm. Với Hệ F, cách đọc này thất bại.

::: theorem thm:sysf-reynolds (Reynolds) {lean="none: phát biểu nói về các mô hình của System F trong lý thuyết tập hợp cổ điển, mà Lean không định nghĩa"}
Giả sử một mô hình của Hệ F trong lý thuyết tập hợp cổ điển gán cho mỗi kiểu một tập hợp và cho mỗi hạng thức một phần tử của tập hợp đó, một khi các biến tự do đã được gửi tới các tập hợp và các phần tử. Giả sử mô hình có các tính chất sau:

1. một biến kiểu cho tập hợp mà nó được gửi tới, và $A \to B$ cho tập hợp mọi hàm từ tập hợp của $A$ tới tập hợp của $B$;
2. một phần tử của tập hợp của $\forall X.A$ cho một phần tử của tập hợp của $A$ với mỗi tập hợp mà $X$ được gửi tới, và được xác định bởi các phần tử đó;
3. $A[X := B]$ cho tập hợp của $A$ khi $X$ được gửi tới tập hợp của $B$;
4. $M\,N$ cho hàm của $M$ áp dụng vào phần tử của $N$, $M\,[B]$ cho phần tử của $M$ tại tập hợp của $B$, và các hạng thức β-bằng nhau cho cùng một phần tử.

Khi đó $\mathrm{true}$ và $\mathrm{false}$ cho cùng một phần tử.
:::

Ta phát biểu định lý mà không chứng minh [@reynolds1984]. Chứng minh lấy kiểu $T = \forall X.(F(X) \to X) \to X$ với $F(X) = (X \to \mathrm{Bool}) \to \mathrm{Bool}$. Trong một mô hình như vậy, tập hợp của $T$ sẽ chứa một bản sao của tập hợp mọi tập hợp các tập con của chính nó, điều mà định lý Cantor cấm.

## Tính phi vị từ trong Lean

Lean có tính phi vị từ ở một chỗ duy nhất: kiểu `Prop` của các mệnh đề. Một mệnh đề có thể lượng hóa trên mọi mệnh đề, còn một kiểu lượng hóa trên mọi kiểu của `Type` thì nằm ở vũ trụ kiểu cao hơn một bậc, như F4 đã giải thích về vũ trụ kiểu (@def:typ-universe):

```lean
#check (∀ p : Prop, p)        -- ∀ (p : Prop), p : Prop
#check (∀ α : Type, α → α)    -- (α : Type) → α → α : Type 1

theorem pid : ∀ p : Prop, p → p := fun _ h => h
example : ∀ p : Prop, p → p := pid (∀ p : Prop, p → p) pid

def tid : ∀ α : Type, α → α := fun _ a => a
```

Lean áp dụng chứng minh `pid` của $\forall p.\,p \to p$ cho chính phát biểu của nó và cho chính nó, như Hệ F làm với $\mathrm{id}$. Cùng phép áp dụng đó với `tid` thì thất bại. Với `tid (∀ α : Type, α → α) tid`, Lean báo lỗi không khớp kiểu trong phép áp dụng: đối số `(α : Type) → α → α` có kiểu `Type 1`, nhưng `tid` chờ một kiểu của `Type`. `Prop` phi vị từ vẫn an toàn vì một chứng minh của một mệnh đề không mang dữ liệu nào, theo tính không phân biệt chứng minh của F4 (@prop:typ-proof-irrelevance), và Lean không có kiểu của mọi kiểu, thứ sẽ dẫn tới mâu thuẫn (@prop:typ-no-type-in-type). Chương 10 quay lại nghịch lý này.
