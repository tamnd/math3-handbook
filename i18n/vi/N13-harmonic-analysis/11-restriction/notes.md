---
title: "Ghi chú"
source: content/N13-harmonic-analysis/11-restriction/notes.md
source_hash: "785c5a57"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong những năm 1960, Stein phát hiện rằng biến đổi Fourier của một hàm trong $L^p$ có thể được hạn chế lên một mặt cầu với một số $p > 1$. Bài báo năm 1970 của Fefferman chứa kết quả này và cách dùng nó cho các trung bình Bochner-Riesz [@fefferman1970]. Tomas chứng minh cận với số mũ $2$ trên mặt cầu với mọi $p$ nhỏ hơn đầu mút vào năm 1975 [@tomas1975], và Stein chứng minh trường hợp đầu mút. Năm 1974 Zygmund xét cả đường tròn trong $\mathbb{R}^2$ lẫn các điểm nguyên trên một đường tròn [@zygmund1974]. Strichartz nghiên cứu các mặt bậc hai vào năm 1977 và suy ra các cận theo không thời gian cho nghiệm của các phương trình vi phân [@strichartz1977]. Keel và Tao chứng minh các trường hợp đầu mút với các số mũ khác nhau theo không gian và thời gian [@keeltao1998].

Trong mặt phẳng, Carleson và Sjölin chứng minh các cận cho các trung bình Bochner-Riesz vào năm 1972 [@carlesonsjolin1972]. Trong số chiều cao hơn, Bourgain vượt qua số mũ của Stein và Tomas vào năm 1991 [@bourgain1991]. Chứng minh của ông dùng các cận cho các ống mỏng theo nhiều hướng. Phép tách rời [@bourgaindemeter2015] và phân hoạch bằng đa thức [@guth2016] là các công cụ ra đời sau. Foschi tìm được các hằng số tốt nhất trong @thm:hrs-strichartz với $n = 1$ và $n = 2$ [@foschi2007].

## Đi tiếp từ đây

Chương 12 liên hệ bài toán hạn chế với các tập chứa một đoạn thẳng theo mỗi hướng. Chương đó cũng chứng minh rằng hình cầu không phải là một nhân tử trên $L^p$ với $p \ne 2$. N22 dùng các cận của Mục 11.5, với nhiều số mũ hơn, cho các phương trình tán sắc phi tuyến. N36 trình bày phép tách rời.

## Sách khác

[@stein1993, Chapters VIII and IX] chứng minh định lý Stein-Tomas bằng một họ giải tích các toán tử và trình bày các trung bình Bochner-Riesz. [@mattila2015, Chapters 19 to 21] có định lý này cho mặt cầu và cho trường hợp mặt phẳng. [@demeter2020, Chapters 1 and 2] bắt đầu với bài toán hạn chế và dẫn đến phép tách rời.

Mathlib có biến đổi Fourier trên $L^1$, $L^2$ và $\mathcal{S}$, và có độ đo mặt của mặt cầu [@mathlib2026]. Thư viện này chưa có định lý hạn chế nào.
