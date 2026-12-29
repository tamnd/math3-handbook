---
title: "Ghi chú"
source: content/D13-posets-lattices-matroids/10-matroid-duality-minors/notes.md
source_hash: "16de21ad"
translator: agent
reviewed_by: ""
---

## Lịch sử

H. Whitney đưa ra khái niệm matroid năm 1935 [@whitney1935]. Theo tường thuật của J. Geelen, B. Gerards và G. Whittle, trong cùng bài báo đó, ông đã hỏi những matroid nào đến từ các vectơ [@geelengerardswhittle2014]. Ba năm trước đó, trong bài báo về các đồ thị không tách được và các đồ thị phẳng, Whitney đã định nghĩa đối ngẫu của một đồ thị qua hạng và số khuyết của các đồ thị con của nó. Trong bài báo đó, ông chứng minh rằng một đồ thị là phẳng khi và chỉ khi nó có một đối ngẫu như vậy [@whitney1932c]. Nói bằng ngôn ngữ của matroid, đây là khẳng định của @thm:mdm-planar rằng $M(G)^{*}$ là matroid đồ thị khi và chỉ khi $G$ phẳng [@geelengerardswhittle2014].

Năm 1958, W. T. Tutte đã chứng minh rằng $U_{2,4}$ là minor cấm duy nhất đối với các matroid nhị phân [@tutte1958; @geelengerardswhittle2014]. Danh sách các minor cấm đối với các matroid đồ thị cũng là của ông [@geelengerardswhittle2014]. Trong bài báo năm 1966 về tính liên thông trong matroid, Tutte đã chứng minh một kết quả về mỗi phần tử $e$ của một matroid liên thông: ít nhất một trong hai phép, xóa $e$ hoặc co $e$, cho một matroid liên thông. Đây là kết quả của @thm:mdm-connected [@tutte1966]. R. E. Bixby và P. D. Seymour đã chứng minh độc lập với nhau rằng các matroid tam phân có bốn minor cấm, như R. Reid đã thông báo trước đó. Các bài báo của họ xuất hiện năm 1979 [@bixby1979; @seymour1979; @geelengerardswhittle2014]. @sec:mdm-frontier nêu lịch sử về sau của các danh sách.

Bất đẳng thức của @lem:mdm-ingleton mang tên A. W. Ingleton. Bài báo năm 1971 của ông nêu các điều kiện mà một matroid phải thỏa mãn để biểu diễn được [@ingleton1971].

## Đi tiếp từ đây

Chương tiếp theo của cuốn sách này xây dựng đa thức Tutte của một matroid từ phép xóa và phép co. Đối ngẫu của @thm:mdm-dual hoán đổi hai biến của đa thức, và tổng trực tiếp của @sec:mdm-connected nhân các đa thức với nhau.

Ngoài cuốn sách này, D3 chứng minh các định lý của Kuratowski và Wagner về đồ thị phẳng, mà @sec:mdm-planar dùng đến. Chương 8 của C7 dùng matroid cho tối ưu hóa, với giao và hợp của hai matroid.

## Sách khác

Sách của Oxley [@oxley2011] trình bày kỹ về đối ngẫu, minor, tính liên thông, matroid biểu diễn được và matroid nhị phân, với chứng minh đầy đủ. Bài tường thuật của Geelen, Gerards và Whittle [@geelengerardswhittle2014] là một bài viết ngắn về giả thuyết của Rota và về công trình chứng minh giả thuyết đó.

Mathlib có đối ngẫu `Matroid.dual`, phép xóa `Matroid.delete`, phép co `Matroid.contract`, quan hệ `Matroid.IsMinor`, và tổng `Matroid.disjointSum` của hai matroid trên hai tập rời nhau [@mathlib2026]. @exr:mdm-lean-dual-dual dùng định lý `Matroid.dual_dual`. Ở commit mà cuốn sách này dùng, Mathlib không có matroid của các vectơ, không có matroid đều và không có tính liên thông của matroid.
