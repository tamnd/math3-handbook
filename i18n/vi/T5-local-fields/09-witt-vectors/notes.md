---
title: "Ghi chú"
source: content/T5-local-fields/09-witt-vectors/notes.md
source_hash: "cf92a920"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1934, Hasse và Schmidt đặt câu hỏi: một trường đầy đủ với một định giá rời rạc phụ thuộc vào trường thặng dư của nó như thế nào [@hasseschmidt1934]? Năm 1936, Teichmüller dùng các đại diện nhân tính để nghiên cứu câu hỏi này [@teichmuller1936]. Một năm sau, Witt công bố các đa thức của chương này [@witt1937b]. Bài báo của ông có cả hai ứng dụng: các trường đầy đủ có đặc số $0$ với trường thặng dư hoàn chỉnh, và các mở rộng cyclic bậc $p^n$ trong đặc số $p$. @lem:lwit-dwork là của Dwork. Nó làm cho chứng minh của @thm:lwit-integral ngắn gọn.

Năm 2021, Commelin và Lewis mô tả việc họ hình thức hóa lý thuyết các vectơ Witt trong Lean [@commelinlewis2021]. Một chứng minh hình thức không thể lặng lẽ bỏ qua bước nâng lên một vành đa thức, nên họ đã viết các tactic cho bước này. Lý thuyết về các không gian perfectoid của Scholze từ năm 2012 là một cách dùng hiện đại của các bản nghiêng trong @sec:lwit-view [@scholze2012].

## Đi tiếp từ đây

Chương 10 mô tả các mở rộng abel của các trường địa phương, và trong đặc số $p$, các mở rộng trong @thm:lwit-artin-schreier thuộc số đó. T14 trình bày lý thuyết của @sec:lwit-view: bản nghiêng, vành $W(R)$ và ánh xạ $\theta$ của nó. Cũng có các vectơ Witt dùng được cho mọi số nguyên tố cùng một lúc. Các thành phần ma của chúng ứng với mọi số tự nhiên thay cho các lũy thừa của $p$, và [@hazewinkel2009] trình bày chúng.

## Sách khác

Vành $W(A)$ và phép phân loại các vành đầy đủ được trình bày ngắn gọn trong [@serre1979, Chương II, Các mục 5 và 6]. Các bài tập của [@neukirch1999, Chương II, Mục 4] xây dựng lý thuyết này từng bước. Một bài tổng quan dài với nhiều phép dựng khác là [@hazewinkel2009].

Mathlib có vành `WittVector p R` với mỗi vành giao hoán $R$ [@mathlib2026]. Định lý `wittStructureInt_existsUnique` là @thm:lwit-integral. Các quy tắc $FV = p$ và $VF = p$ là `WittVector.frobenius_verschiebung` và `WittVector.verschiebung_frobenius`, và `WittVector.equiv` là đẳng cấu $W(\mathbb{F}_p) \cong \mathbb{Z}_p$. Với một trường hoàn chỉnh, vành định giá rời rạc là `WittVector.isDiscreteValuationRing`. Ánh xạ $\theta$ là `WittVector.fontaineTheta`. @thm:lwit-mixed và @thm:lwit-artin-schreier là các việc còn để ngỏ cho phần Lean của bộ sách này.
