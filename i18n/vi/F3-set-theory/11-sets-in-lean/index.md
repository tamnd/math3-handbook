---
title: "Tập hợp trong Lean: kiểu, Set, Cardinal, Ordinal và ZFSet"
source: content/F3-set-theory/11-sets-in-lean/index.md
source_hash: "075e2b7e"
translator: agent
reviewed_by: ""
---

Mỗi chương của tập sách này kết thúc bằng một mục về Lean. Chương này gom các mục đó lại và giải thích nền tảng nằm bên dưới chúng. Lean không được xây dựng trên ZFC. Các đối tượng của nó là các hạng thức, và mỗi hạng thức có một kiểu. Vì vậy các câu hỏi của tập sách này, về tập hợp, về kích thước và về thứ tự tốt, mang bốn dạng khác nhau trong Lean, và @fig:stl-opening cho thấy chúng.

::: figure fig:stl-opening {fig=f3-stl-opening width=0.95}
Bốn cách của chương này để nói về kích thước trong Lean. Một `Set α` là một vị từ trên một kiểu. Một `Cardinal` là một kiểu sai khác một tương đương, một `Ordinal` là một thứ tự tốt sai khác một đẳng cấu, và một `ZFSet` là một tiền tập hợp sai khác một đẳng thức ngoại diên.
:::

Mục 11.1 giải thích `Set α`, kiểu các vị từ trên một kiểu, và nó khác một tập của ZFC như thế nào. Mục 11.2 và 11.3 dựng các bản số và các số thứ tự như các thương, và chúng gặp các vũ trụ của Lean. Mục 11.4 nói về tiên đề chọn, một tiên đề của Lean. Mục 11.5 dựng `ZFSet`, một mô hình của ZFC bên trong Lean. Mục 11.6 chứng minh lại cột mốc của tập sách này trong Lean, và Mục 11.7 so sánh các lớp của ZFC với các vũ trụ của Lean.

Mọi đoạn mã của chương này đã được kiểm tra bằng Lean 4 và Mathlib. Mỗi bài tập là một đoạn Lean cần hoàn thành, và mỗi lời giải đều biên dịch được.

## Mục tiêu

Sau chương này bạn có thể:

- đọc `Set α` như kiểu các vị từ trên `α`, và chứng minh các sự kiện nhỏ về tập hợp bằng `ext` và `simp`;
- giải thích cách Mathlib dựng `Cardinal` và `Ordinal` như các thương, và vì sao chúng nằm ở vũ trụ cao hơn một bậc;
- đọc nghịch lý Burali-Forti như phát biểu `not_small_ordinal` về các vũ trụ;
- tìm ba tiên đề của Lean bằng `#print axioms`, và chỉ ra chỗ một chứng minh dùng tiên đề chọn;
- giải thích cách các tiền tập hợp và thương `ZFSet` của chúng cho một mô hình của ZFC, và tìm các tiên đề của ZFC như các định lý của Mathlib;
- theo dõi từng bước chứng minh Lean rằng $2^{\aleph_0} \ne \aleph_\omega$;
- so sánh các lớp thực sự của ZFC với các vũ trụ của Lean.

## Kiến thức cần có

Bạn cần các tiên đề của Chương 1, cùng với các lớp và định lý rằng không có tập của mọi tập (@def:zfc-class, @thm:zfc-no-universal-set, @def:zfc-zfc). Bạn cần các kiểu thứ tự và nghịch lý Burali-Forti từ Chương 3 (@def:wo-order-type, @thm:wo-burali-forti), các bản số từ Chương 6 (@def:crd-cardinal, @thm:crd-hessenberg), và bổ đề Zorn từ Chương 7 (@thm:cho-zorn). Mục 11.6 dùng định lý König và hệ quả của nó từ Chương 8 (@thm:cof-konig, @cor:cof-continuum-not-aleph-omega). Bạn cần đọc được các chứng minh Lean ngắn, như F1, Chương 12 dạy.
