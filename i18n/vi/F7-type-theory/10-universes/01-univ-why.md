---
title: "Vì sao một kiểu của các kiểu là quá nhiều"
source: content/F7-type-theory/10-universes/01-univ-why.md
source_hash: "1438aaea"
translator: agent
reviewed_by: ""
---

Một lý thuyết kiểu cần các kiểu của các kiểu. Kiểu của hàm đồng nhất trên mọi kiểu, $\Pi A{:}*.\,A \to A$, lượng hóa trên các kiểu, nên nó cần một cái tên $*$ cho tập hợp các kiểu. `List` nhận một kiểu và cho ra một kiểu, nên nó là một hạng thức của một kiểu $* \to *$. Mục này hỏi bản thân $*$ nằm ở đâu, và vì sao câu trả lời đầu tiên thất bại.

## Một kiểu cho mọi kiểu

Trong khối lập phương λ của Chương 7, câu trả lời là một loại thứ hai: $* : \square$, và $\square$ không có kiểu (@def:dept-pts). Phép tính các cấu trúc có thể lập $* \to *$, thuộc loại $\square$, nhưng không thể lượng hóa trên các kind, vì $\Pi K{:}\square.\,K$ cần một tiên đề cho $\square$. Cách ngắn nhất để bỏ giới hạn này là một loại duy nhất với tiên đề $* : *$. Khi đó mỗi kiểu, mỗi kind và chính loại đó đều là các hạng thức của một vũ trụ, và mọi lượng từ đều được phép.

Lý thuyết kiểu đầu tiên của Martin-Löf, năm 1971, đã đi theo cách này, với một vũ trụ $V$ và quy tắc $V \in V$ [@martinlof1971]. Quy tắc này tự nhiên, vì vũ trụ chứa mọi kiểu, nên nó phải chứa chính nó. Nó cũng là bước mà lý thuyết tập hợp ngây thơ đã đi khi lập tập hợp của mọi tập hợp.

## Bài học từ các nghịch lý

Russell tìm ra tập hợp của mọi tập hợp không là phần tử của chính nó. Nếu nó là phần tử của chính nó thì nó không phải, và nếu nó không phải thì nó lại là. Lối thoát của ông là một hệ thứ bậc: các cá thể có kiểu 0, các lớp cá thể có kiểu 1, các lớp của những lớp này có kiểu 2, và một lớp chỉ được chứa những thứ có kiểu thấp hơn [@russell1908]. Câu hỏi “$x$ có là phần tử của $x$ không?” khi đó không có nghĩa, vì hai vế của $\in$ phải khác kiểu.

Năm 1972, Girard chỉ ra rằng $* : *$ không nhất quán theo cùng cách đó, bằng một dạng lý thuyết kiểu của nghịch lý Burali-Forti về thứ tự của mọi số thứ tự [@girard1972]. Có một hạng thức đóng thuộc kiểu $\Pi q{:}*.\,q$, nên mọi kiểu đều có một hạng thức, và mọi mệnh đề đều có một chứng minh. @sec:univ-girard-paradox đưa ra chứng minh theo dạng ngắn của Hurkens.

## Kế hoạch của Lean

Lean đi theo Russell. Nó có một tháp các vũ trụ, `Sort 0`, `Sort 1`, `Sort 2`, và cứ thế, với `Sort u : Sort (u + 1)` (@def:typ-universe). `Sort 0` là `Prop` và `Sort (u + 1)` là `Type u`. Không vũ trụ nào là hạng thức của chính nó, nên nghịch lý không có chỗ để bắt đầu. Một kiểu lượng hóa trên `Type u` nằm trong `Type (u + 1)`, và cùng quy tắc đó đưa mỗi lượng từ lên một cấp.

Tháp này đặt ra bốn câu hỏi. Một kiểu trong `Type` có cũng nằm trong `Type 1` không (@sec:univ-hierarchy)? Một định nghĩa làm việc ở mọi cấp cùng lúc như thế nào (@sec:univ-levels)? Một lượng từ trên `Prop` có buộc phải đi lên không (@sec:univ-prop)? Những chứng minh nào có thể được tháo ra để cho dữ liệu (@sec:univ-irrelevance)?

::: check chk:univ-why
1. Trong phép tính các cấu trúc, những biểu thức nào trong $* \to *$, $\square \to *$ và $\Pi A{:}*.\,A$ có kiểu?
2. `Type → Type` nằm trong vũ trụ nào của Lean?
:::
