---
title: "Ghi chú"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/notes.md
source_hash: "2dd169ef"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1930, Tychonoff đã chỉ ra rằng các không gian chính quy hoàn toàn chính là các không gian con của các khối lập phương $[0, 1]^J$ [@tychonoff1930]. Năm 1937, Čech đã dựng compact hóa lớn nhất như một bao đóng trong một khối lập phương, với ký hiệu $\beta$ [@cech1937]. Cùng năm đó, Stone đã dựng nó bằng các phương pháp đại số [@stone1937], và Pospíšil đã chứng minh rằng $\beta \mathbb{N}$ có $2^{\mathfrak{c}}$ điểm [@pospisil1937]. Năm 1938, Wallman đã dựng compact hóa của mình từ các siêu lọc đóng [@wallman1938]. Năm 1948, Hewitt đã nghiên cứu vành $C(X)$ các hàm thực liên tục và mối liên hệ của nó với $\beta X$ [@hewitt1948]. Gillman và Jerison đã lấy các tập không điểm và các z-siêu lọc làm công cụ chính trong cuốn sách năm 1960 của họ [@gillmanjerison1960], và Mục 3.3 đi theo hai ông.

Năm 1956, Rudin đã chứng minh rằng khi có giả thuyết continuum, $\mathbb{N}^*$ không thuần nhất tôpô [@rudin1956]. Năm 1958, Gleason đã đặc trưng các không gian Hausdorff compact xạ ảnh [@gleason1958]. Định lý Parovičenko xuất hiện năm 1963 [@parovicenko1963], và năm 1978, van Douwen và van Mill đã chứng minh điều ngược lại của nó [@vandouwenvanmill1978]. Năm 1971, Bellamy đã chứng minh rằng $H^*$ không phân tích được [@bellamy1971]. Mô hình của Shelah, trong đó mỗi phép đồng phôi của $\mathbb{N}^*$ lên chính nó là tầm thường, nằm trong cuốn sách năm 1982 của ông [@shelah1982].

## Đi tiếp từ đây

Chương sau dùng Mục 3.4 để chứng minh rằng $\dim \beta X = \dim X$ với $X$ chuẩn tắc. Chương về các continuum không phân tích được, ở phần sau của cuốn sách này, dựng các ví dụ là không gian mêtric để đặt bên cạnh $H^*$ của Bellamy. Cuốn sách G43 Tôpô lý thuyết tập hợp, đang trong kế hoạch, nghiên cứu $\mathbb{N}^*$ với các tiên đề khác.

Trong Mathlib [@mathlib2026], tệp `Mathlib/Topology/Compactification/StoneCech.lean` dựng `StoneCech` từ các siêu lọc, với `stoneCechUnit`, `denseRange_stoneCechUnit`, `stoneCechExtend`, `stoneCechExtend_stoneCechUnit` và `continuous_stoneCechExtend`. Tệp `Mathlib/Topology/ExtremallyDisconnected.lean` có `ExtremallyDisconnected`, `CompactT2.Projective`, `StoneCech.projective` và định lý Gleason `CompactT2.projective_iff_extremallyDisconnected`. Mathlib không có z-siêu lọc và không có compact hóa Wallman. Tệp Lean của chương này sẽ là Math3/G27/Ch03StoneCech.lean.

## Sách khác

Gillman và Jerison [@gillmanjerison1960] dựng $\beta X$ từ các z-siêu lọc và nghiên cứu nó cùng với vành $C(X)$. Walker [@walker1974] trình bày đầy đủ về $\beta X$ và về $\mathbb{N}^*$. Engelking [@engelking1989, Section 3.6] chứng minh các tính chất chính của $\beta X$.
