---
title: Ghi chú
source: content/P6-stochastic-calculus/06-martingale-problem/notes.md
source_hash: "16e72381"
translator: agent
reviewed_by: ""
---

## Lịch sử

Skorokhod dựng nghiệm của các phương trình ngẫu nhiên có hệ số liên tục như giới hạn theo phân phối của các xấp xỉ, và biểu diễn các giới hạn trên cùng một không gian xác suất [@skorokhod1961], [@skorokhod1965]. Đây là phương pháp của Mục 6.5. Tanaka nghiên cứu giá trị tuyệt đối của chuyển động Brown qua thời gian địa phương của nó [@tanaka1963], và phương trình có hệ số là dấu của nghiệm bắt nguồn từ công trình này. Stroock và Varadhan đặt ra bài toán martingale cho một toán tử cấp hai và chứng minh rằng nó đặt chỉnh khi $a$ liên tục, eliptic đều và $b$ bị chặn [@stroockvaradhan1969]. Cuốn sách của họ phát triển lý thuyết này, cùng với tính Markov mạnh [@stroockvaradhan1979]. Yamada và Watanabe chứng minh tính duy nhất theo quỹ đạo trong trường hợp một chiều dưới một điều kiện về môđun, và chỉ ra rằng sự tồn tại nghiệm yếu cùng với tính duy nhất theo quỹ đạo cho một nghiệm mạnh [@yamadawatanabe1971]. Zvonkin khử một độ trôi bị chặn và đo được bằng một phép đổi biến không gian [@zvonkin1974]. Engelbert và Schmidt tìm ra các điều kiện chính xác cho sự tồn tại nghiệm yếu và tính duy nhất theo phân phối của $dX_t = \sigma(X_t) \, dB_t$ [@engelbertschmidt1985].

## Đi tiếp từ đây

Bằng một phép đổi độ đo, Chương 7 dựng nghiệm yếu của $dX_t = b(X_t) \, dt + dB_t$ với $b$ là hàm Borel bị chặn, không cần $b$ liên tục. Chương 9 chứng minh công thức Tanaka, và Mục 9.7 dùng nó để chứng tỏ rằng không nghiệm nào của @eq:wsol-tanaka thích nghi với bộ lọc đầy đủ hóa của $B$. Chương 12 nghiên cứu toán tử sinh $\mathcal{L}$ và nửa nhóm của một quá trình khuếch tán, và nối bài toán martingale của Mục 6.4 với phương trình lùi của Mục 6.6.

## Sách khác

[@karatzasshreve1991, Sections 5.3 and 5.4] trình bày nghiệm yếu, định lý Yamada-Watanabe và bài toán martingale, cùng với sự tồn tại và tính Markov mạnh cho các bài toán đặt chỉnh. [@revuzyor1999, Chapter IX] trình bày nghiệm yếu, ví dụ Tanaka và tính duy nhất theo quỹ đạo trong trường hợp một chiều. [@stroockvaradhan1979] là tài liệu chuẩn về bài toán martingale. [@ethierkurtz1986, Chapter 4] trình bày bài toán martingale cho các toán tử sinh tổng quát, kể cả các quá trình có bước nhảy. [@ikedawatanabe1989, Chapter IV] chứng minh định lý tồn tại của Skorokhod và định lý Yamada-Watanabe.

Mathlib có `MeasureTheory.Martingale`, tính chất mà @def:wsol-martingale-problem đòi hỏi ở $M^f$, và `ODE_solution_unique`, tính duy nhất của nghiệm của một phương trình vi phân thường có vế phải Lipschitz; @exr:wsol-peano-lean cho thấy tính chất này không đúng nếu bỏ điều kiện Lipschitz. Tại commit dùng cho quyển này, Mathlib không có tích phân ngẫu nhiên, không có nghiệm yếu và không có bài toán martingale [@mathlib2026].
