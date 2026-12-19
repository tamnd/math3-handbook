---
title: Tóm tắt
source: content/F7-type-theory/04-cut-elimination/summary.md
source_hash: "03b9bb0e"
translator: agent
reviewed_by: ""
---

- Một dãy suy diễn $\Gamma \Rightarrow C$ có một đa tập các công thức ở bên trái và một công thức ở bên phải (@def:cutel-sequent). Phép tính LJ có một quy tắc phải và một quy tắc trái cho mỗi phép nối và không có quy tắc cấu trúc nào (@def:cutel-lj, @alg:cutel-lj).
- Phép làm yếu và phép co là chấp nhận được và giữ nguyên chiều cao, và hầu hết các quy tắc đều nghịch đảo được (@lem:cutel-weaken, @prop:cutel-inversion, @thm:cutel-admissible). Quy tắc cắt dùng một bổ đề (@def:cutel-cut).
- Các hạng thức chứng minh và các phép suy dẫn trong LJ + Cut dịch được sang nhau; một phép loại bỏ có phần chính không phải là biến trở thành một phép cắt, và một phép suy dẫn không có phép cắt cho một hạng thức chuẩn tắc (@thm:cutel-translation).
- Mọi phép cắt đều khử được (@thm:cutel-hauptsatz, @lem:cutel-cut, @fig:cutel-principal, @alg:cutel-eliminate), nhưng kích thước có thể tăng theo hàm mũ (@prop:cutel-growth, @fig:cutel-growth).
- Các phép suy dẫn không có phép cắt có tính chất công thức con (@prop:cutel-subformula), từ đó suy ra tính phi mâu thuẫn, tính chất tuyển (@prop:cutel-disjunction), tính quyết định được (@prop:cutel-decidable) và nội suy Craig (@thm:cutel-interpolation).
- Việc tìm kiếm trong LJ có thể lặp vô hạn (@fig:cutel-loop). Phép tính G4ip có các tiền đề nhỏ hơn kết luận của chúng theo một thứ tự đa tập, nên việc tìm kiếm trong nó dừng (@def:cutel-g4ip, @thm:cutel-g4ip-terminates, @alg:cutel-g4ip). Nó suy dẫn được cùng các dãy suy diễn như LJ (@prop:cutel-g4ip-equivalent), và `itauto` của Lean chạy nó.
- LK cho phép nhiều công thức ở bên phải và suy dẫn được các hằng đúng cổ điển. Mọi quy tắc của nó đều khả nghịch, nên việc tìm kiếm trong nó quyết định được tính đúng, và từ đó suy ra khử cắt cho LK (@alg:cutel-lk, @thm:cutel-lk).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma \Rightarrow C$ | dãy suy diễn với vế trái $\Gamma$ và vế phải $C$ | @sec:cutel-sequents |
| $h^*(\Gamma \Rightarrow C)$ | chiều cao nhỏ nhất của một phép suy dẫn của một dãy suy diễn | @sec:cutel-consequences |
| $\top$ | công thức $\bot \to \bot$ | @sec:cutel-consequences |
| $w(A)$ | trọng số của một công thức | @sec:cutel-g4ip |
| $N \prec M$ | thứ tự đa tập trên các trọng số | @sec:cutel-g4ip |
| $\Gamma \Rightarrow \Delta$ | một dãy suy diễn của LK, với một đa tập ở bên phải | @sec:cutel-lk |
