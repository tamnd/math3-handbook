---
title: Bài tập
source: content/F4-formal-mathematics/10-large-projects/exercises.md
source_hash: "e6989186"
translator: agent
reviewed_by: ""
---

Các bài tập dùng Lean dùng Mathlib ở phiên bản được ghim của cuốn sách này. Các bài tập dùng Go dùng chương trình `examples/F4/blueprint` của Mục 10.2.

::: exercise exr:blue-read-frontier {level=1}
Trong bản thiết kế của định lý cơ bản của số học ở Mục 10.2 (@fig:blue-frontier), các nút `def:divides`, `thm:well-ordering` và `def:gcd` đã được chứng minh, và không nút nào khác đã được chứng minh. Những nút nào sẵn sàng? Những nút nào chờ, và chờ gì?
:::

::: exercise exr:blue-draw-short {level=1}
Hãy viết một bản thiết kế cho định lý Euclid rằng có vô hạn số nguyên tố (@thm:infinitely-many-primes), với chứng minh của nó từ F1. Dùng nhiều nhất sáu nút. Vẽ đồ thị phụ thuộc của nó và đưa ra một thứ tự tô pô.
:::

::: exercise exr:blue-colours {level=1}
Một nút của một bản thiết kế có phát biểu trong Lean nhưng chưa có chứng minh. Nó dùng hai nút. Một trong hai nút đó đã được chứng minh, và nút kia có phát biểu trong Lean nhưng chưa có chứng minh. Nút này ở trạng thái nào của chương này? Công việc trên chứng minh của nó có thể bắt đầu theo quy tắc của `leanblueprint` không?
:::

::: exercise exr:blue-history-order {level=1}
Hãy xếp các mục sau theo thứ tự thời gian, và nêu hệ thống chứng minh của mỗi mục. Danh sách: định lý cấp lẻ, cuốn *Grundlagen* của Landau, Liquid Tensor Experiment, định lý bốn màu, Flyspeck, và giả thuyết PFR. Với mỗi mục, lấy năm mà chứng minh hình thức của nó hoàn thành.
:::

::: exercise exr:blue-write-chapter {level=2}
Hãy viết ba nút của một bản thiết kế cho Chương 9 theo dạng LaTeX của `leanblueprint`: định lý về hạng và số khuyết (@thm:fla-rank-nullity), tiêu chuẩn của @thm:fla-kernel-injective, và @cor:fla-injective-iff-surjective, hệ quả về các toán tử. Dùng các tên Mathlib `LinearMap.finrank_range_add_finrank_ker`, `LinearMap.ker_eq_bot` và `LinearMap.injective_iff_surjective` trong `\lean`. Mỗi chứng minh cần những `\uses` nào?
:::

::: exercise exr:blue-orders {level=2}
Một bản thiết kế có năm nút $a, b, c, d, e$. Nút $b$ dùng $a$, nút $c$ dùng $a$, nút $d$ dùng $b$ và $c$, và $e$ không dùng nút nào. Nó có bao nhiêu thứ tự tô pô? Hãy liệt kê những thứ tự bắt đầu bằng $e$.
:::

::: exercise exr:blue-workers-bound {level=2}
Một bản thiết kế có $n$ nút, và đường đi dài nhất của nó có $L$ nút. Mỗi nút tốn của một người làm một ngày. Hãy chứng minh rằng $k$ người làm cần ít nhất $\max(L, \lceil n/k \rceil)$ ngày. Hãy so cận này với số ngày của đồ thị PFR ở Mục 10.4, với $n = 94$, $L = 17$ và $k = 2$, $4$ và $8$.
:::

::: exercise exr:blue-eight-days {level=3}
Hãy chứng minh rằng hai người làm không thể hoàn thành bản thiết kế của định lý cơ bản của số học ở Mục 10.2 trong bảy ngày, dù đường đi dài nhất của nó có bảy nút. Vậy kế hoạch tám ngày của chương trình là kế hoạch tốt nhất.
:::

::: exercise exr:blue-leanblueprint-ready {level=2}
Vào ngày thứ không, một người phát biểu cả 13 nút của bản thiết kế của định lý cơ bản của số học trong Lean, mỗi nút với `sorry` là chứng minh. Theo quy tắc của `leanblueprint`, những chứng minh nào có thể bắt đầu? Khi đó hai người làm cần bao nhiêu ngày? Vì sao điều này không mâu thuẫn với @exr:blue-workers-bound?
:::

::: exercise exr:blue-frontier-run {level=2 compute=true}
Hãy chạy các bài kiểm thử của `examples/F4/blueprint` bằng `go test`. Sau đó viết một bài kiểm thử chứng minh mọi nút sẵn sàng của đồ thị PFR cùng một lúc, vòng này qua vòng khác, và in kích thước của mỗi tuyến đầu. Có bao nhiêu vòng, và vì sao số này là độ dài của đường đi dài nhất?
:::

::: exercise exr:blue-ready-lean {level=3 lean=true}
Hãy hình thức hóa @prop:blue-ready-nodes, mệnh đề về các nút sẵn sàng. Lấy một kiểu `α` của các nút, một quan hệ `uses : α → α → Prop` cho các cung và một tập `done : Set α`. Định nghĩa `Ready uses done b`. Chứng minh rằng hai nút sẵn sàng không dùng nhau. Sau đó chứng minh rằng có một nút sẵn sàng khi `α` hữu hạn, `uses` không có chu trình, và có một nút chưa xong. Hãy diễn đạt việc không có chu trình bằng `Relation.TransGen`.
:::

::: exercise exr:blue-two-nodes {level=3 lean=true}
Hãy chứng minh hai nút của bản thiết kế ở Mục 10.2 trong Lean, trên các số nguyên. Trước hết là `lem:div-coprime-divides`: nếu `IsCoprime a b` và `a ∣ b * c`, thì `a ∣ c`. Chỉ dùng định nghĩa của `IsCoprime`. Sau đó là bổ đề Euclid cho một `p : ℤ` bất khả quy, với bổ đề thứ nhất và `Irreducible.coprime_iff_not_dvd`.
:::

::: exercise exr:blue-kepler {level=4 source=hales2017}
Hãy đọc phần mở đầu của bài báo về Flyspeck [@hales2017]. Những phần nào của chứng minh năm 1998 là các phép tính? Dự án đã kiểm tra từng phần đó thế nào, và vì sao nó dùng hai hệ thống chứng minh? Bài báo nói gì về thời gian mà dự án đã mất?
:::

::: exercise exr:blue-lte-lessons {level=4 source=commelin2024}
Hãy đọc bài báo của Commelin và Topaz về Liquid Tensor Experiment [@commelin2024]. Một ranh giới trừu tượng là gì, và cách phát triển dẫn dắt bởi đặc tả mà họ mô tả là gì? Hãy tìm một ví dụ cho mỗi điều trong Chương 9 của cuốn sách này.
:::
