---
title: "Cùng một hình dạng"
source: content/F11-homotopy-type-theory/03-equivalences-and-contractible-types/01-eqvt-opening.md
source_hash: "ff21b5e9"
translator: agent
reviewed_by: ""
---

Hãy vẽ các chữ cái in hoa bằng những nét không có bề dày, như trong @fig:eqvt-letters. Ta có thể uốn chữ O thành chữ D: làm phẳng một bên của vòng và giữ nguyên lỗ. Ta có thể co chữ Y lại thành một điểm: kéo mỗi nhánh về tâm, dọc theo chính nó. Trước khi đọc tiếp, hãy xếp các chữ cái in hoa theo hình dạng hiểu như thế. G5 làm việc này trong @ex:htpy-letters và tìm được ba nhóm. Đó là 19 chữ co lại thành một điểm, 6 chữ A, D, O, P, Q và R biến dạng được thành một đường tròn, và chữ B.

Từ “biến dạng” có một nghĩa chính xác trong tôpô. Một ánh xạ $f : X \to Y$ là một tương đương đồng luân khi có một ánh xạ $g : Y \to X$ sao cho $g \circ f$ đồng luân với $\mathrm{id}_X$ và $f \circ g$ đồng luân với $\mathrm{id}_Y$ (@def:htpy-equivalence). Với chữ Y và một điểm, cho $f$ đưa mỗi điểm của Y tới điểm đó, và cho $g$ đưa điểm đó tới tâm của Y. Khi đó $f \circ g$ là ánh xạ đồng nhất của điểm. Ánh xạ $g \circ f$ đưa toàn bộ Y tới tâm, và phép biến dạng kéo các nhánh vào là một đồng luân từ $\mathrm{id}$ tới $g \circ f$. Vậy Y là một không gian co rút được (@def:htpy-contractible).

## Câu hỏi cho các kiểu

Trong lý thuyết kiểu, một đồng luân giữa hai ánh xạ là một họ đường (@def:pths-homotopy). Vì vậy định nghĩa của tôpô có một bản chép trực tiếp cho các kiểu. Một ánh xạ $f : A \to B$ là một tương đương khi ta cho một ánh xạ $g : B \to A$ và hai đồng luân
$$\eta : g \circ f \sim \mathrm{id}_A, \qquad \varepsilon : f \circ g \sim \mathrm{id}_B.$$
Chương 1 đã cho dữ liệu như thế với $\mathrm{succ}$ và $\mathrm{pred}$ trên $\mathbb{Z}$ (@prop:mltt-int-successor), và Chương 2 đã cho dữ liệu đó với các đường trong một kiểu Σ (@thm:pths-sigma-paths). Với các tập hữu hạn, bản chép này không có gì bất ngờ. Một song ánh có đúng một nghịch đảo, và các đẳng thức $g(f(x)) = x$ không mang thông tin nào ngoài việc chúng đúng.

Với các kiểu, các đồng luân $\eta$ và $\varepsilon$ là dữ liệu. Chúng là các họ đường, và một kiểu có thể có nhiều đường giữa hai điểm. Vì vậy ta đặt hai câu hỏi.

1. Dữ liệu nào làm cho một ánh xạ $f : A \to B$ trở thành một tương đương?
2. Hai bộ dữ liệu như thế của cùng một ánh xạ $f$ có thể khác nhau không, và điều đó có quan trọng không?

Ta xem qua câu hỏi thứ hai. Đặt $f := \mathrm{id}_A$. Khi đó $g := \mathrm{id}_A$ với $\eta(x) := \mathrm{refl}_x$ và $\varepsilon(x) := \mathrm{refl}_x$ là một lựa chọn. Nhưng với mỗi họ vòng $\ell : \prod_{x : A} (x = x)$, ta cũng có thể lấy $\varepsilon := \ell$, vì $\mathrm{id}_A(\mathrm{id}_A(x)) \equiv x$. Vậy trong dữ liệu của một nghịch đảo kèm hai đồng luân của $\mathrm{id}_A$ có một bản sao của $\prod_{x : A} (x = x)$. Các Chương 6 và 8 dựng một kiểu, đường tròn, có một họ vòng không bằng $\lambda x.\, \mathrm{refl}_x$. Khi đó ánh xạ đồng nhất là một tương đương “theo nhiều cách”, và điều này không hợp với một khái niệm chỉ nên cho biết $f$ có phải là một tương đương hay không.

Chương này đưa ra ba định nghĩa tránh được vấn đề đó: các ánh xạ khả nghịch hai phía của F7 (@def:idty-equivalence), các tương đương nửa liên hợp, và các ánh xạ có thớ co rút được. @sec:eqvt-adjoint dựng mỗi loại dữ liệu trong ba loại từ mỗi loại còn lại. Chương 4 chứng minh rằng với một ánh xạ cố định, mỗi loại trong ba loại dữ liệu này có nhiều nhất một phần tử, sai khác các đường. Cho tới @sec:eqvt-adjoint, một tương đương là một ánh xạ khả nghịch hai phía. Không phát biểu nào và không chứng minh nào của chương này dùng tính ngoại diên của hàm hay tính đơn trị. Ở nơi một câu hỏi cần tính ngoại diên của hàm, phần lời nói rõ điều đó và dừng lại, hoặc một bài tập nêu tên nó như một giả thiết.

Các tập hữu hạn trong gói Go của chương này là một mô hình mà trong đó mỗi ánh xạ có nhiều nhất một nghịch đảo. Gói đó kiểm tra các định nghĩa trên mọi ánh xạ giữa các tập nhỏ. Một mô hình hữu hạn cho thấy các ví dụ. Nó không chứng minh định lý nào của lý thuyết kiểu.

::: check chk:eqvt-opening

1. Các chữ số 0, 4 và 8, cũng vẽ bằng các nét như thế, rơi vào nhóm nào của @fig:eqvt-letters? Hãy vẽ số 4 với phần trên khép kín. Hãy đếm số lỗ.
2. Với $f := \mathrm{id}_A$ và $g := \mathrm{id}_A$, kiểu của $\eta$ là gì? Vì sao $\lambda x.\, \mathrm{refl}_x$ là một phần tử của kiểu đó?
3. Một song ánh $f$ giữa các tập hữu hạn có các nghịch đảo $g$ và $g'$. Vì sao $g = g'$?
:::
