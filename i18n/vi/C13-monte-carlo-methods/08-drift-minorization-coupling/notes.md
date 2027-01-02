---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/notes.md
source_hash: "b973776b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hairer và Mattingly truy nguồn gốc của định lý Harris về công trình của Harris năm 1956, và họ đã đưa ra chứng minh ngắn của @sec:drmc-harris trong một bản thảo năm 2008, được xuất bản năm 2011 [@hairermattingly2011]. Rosenthal đã biến điều kiện trôi và điều kiện chặn dưới thành các cận tường minh cho phương pháp Monte Carlo xích Markov bằng một phép ghép cặp [@rosenthal1995]. Mengersen và Tweedie đã tìm ra khi nào bộ lấy mẫu độc lập và Metropolis bước ngẫu nhiên hội tụ với tốc độ hình học [@mengersentweedie1996]. Jarner và Tweedie đã chỉ ra rằng đuôi nặng loại trừ một tốc độ hình học cho mọi xích kiểu bước ngẫu nhiên [@jarnertweedie2003]. Brown [@brown1971b] và McLeish [@mcleish1974] đã chứng minh các định lý giới hạn trung tâm cho martingale dưới các điều kiện về các phương sai có điều kiện. Glynn và Meyn đã chặn nghiệm của phương trình Poisson bằng hàm độ trôi và suy ra định lý giới hạn trung tâm từ đó [@glynnmeyn1996]. Jones đã viết một bài tổng quan về định lý giới hạn trung tâm cho xích [@jones2004], và Flegal và Jones đã chứng minh tính vững của phương pháp trung bình theo lô [@flegaljones2010].

## Đi tiếp từ đây

Chương 9 chứng minh một phép co cho thuật toán Langevin không hiệu chỉnh bằng một phép ghép cặp đồng bộ của hai xích. Các thanh sai số của các chương sau dựa trên @thm:drmc-chain-clt và trên phương pháp trung bình theo lô.

## Sách khác

Bài tổng quan của Roberts và Rosenthal [@robertsrosenthal2004] trình bày điều kiện trôi, điều kiện chặn dưới, phép ghép cặp và định lý giới hạn trung tâm cho xích, có kèm chứng minh. Durrett [@durrett2019, Section 8.2] chứng minh định lý giới hạn trung tâm cho martingale bằng phép nhúng Skorokhod, cùng với dạng hàm của nó.

Vào ngày 2026-12-31, Mathlib có khoảng cách biến phân toàn phần `MeasureTheory.tvDist`, các độ đo bất biến của hạch `ProbabilityTheory.Kernel.Invariant` và các martingale `MeasureTheory.Martingale`. Nó cũng có hàm đặc trưng của một phân phối chuẩn `ProbabilityTheory.charFun_gaussianReal`, và các lần lặp của một ánh xạ Lipschitz `LipschitzWith.iterate` [@mathlib2026]. Nó không có điều kiện trôi, không có định lý Harris, không có phương trình Poisson cho hạch và không có định lý giới hạn trung tâm cho martingale hay cho xích.
