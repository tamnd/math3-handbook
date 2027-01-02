---
title: "Hội tụ: độ trôi, chặn dưới và ghép cặp"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/index.md
source_hash: "14313843"
translator: agent
reviewed_by: ""
---

Các Chương 6 và 7 đã dựng những xích có phân phối hội tụ về một phân phối mục tiêu $\pi$. Chương này hỏi chúng hội tụ nhanh đến mức nào, và sai số của một trung bình theo xích lớn đến đâu. Một hàm $V$ giảm theo trung bình dưới tác dụng của xích, cùng với một điều kiện chặn dưới trên một tập mức của $V$, trả lời cả hai câu hỏi. Định lý Harris biến hai điều kiện này thành một phép co với các hằng số tường minh. Sau đó phương trình Poisson và một định lý giới hạn trung tâm cho martingale cho ta định lý giới hạn trung tâm cho các trung bình theo xích, cột mốc của cuốn sách này. @fig:drmc-opening cho thấy một bộ lấy mẫu hội tụ nhanh với một phân phối mục tiêu chuẩn và chậm với một phân phối mục tiêu Cauchy.

::: figure fig:drmc-opening {fig=c13-drmc-opening width=0.9}
Khoảng cách theo ô $\hat d_n$ của @sec:drmc-opening sau $n$ bước của Metropolis bước ngẫu nhiên từ $x_0 = 3$, với phân phối mục tiêu chuẩn (hình tròn) và phân phối mục tiêu Cauchy (hình vuông), trên thang lôgarit. Đường nét đứt là mức sàn $0.0173$ của ước lượng. Đường của phân phối chuẩn đi xuống dọc theo một đường thẳng cho đến khi gặp mức sàn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu điều kiện trôi hình học, và kiểm tra nó cho AR(1), cho các xích đếm được và cho Metropolis bước ngẫu nhiên;
- chứng minh định lý Harris dưới dạng một phép co trong một khoảng cách biến phân toàn phần có trọng;
- giải thích vì sao một độ trôi về một tập nhỏ là chưa đủ, và vì sao đuôi nặng loại trừ tốc độ hình học;
- giải phương trình Poisson của một xích, và chứng minh các định lý giới hạn trung tâm cho martingale và cho xích;
- ước lượng phương sai tiệm cận bằng trung bình theo lô, và tính một cỡ mẫu hiệu dụng.

## Kiến thức cần có

Từ Chương 6, bạn cần [[small-set|tập nhỏ]] (@def:gssc-small-set), [[doeblin-condition|điều kiện Doeblin]] cùng định lý của nó (@thm:gssc-doeblin) và xích AR(1) (@prop:gssc-ar1-invariant). Từ Chương 7, bạn cần [[metropolis-hastings-chain|xích Metropolis-Hastings]] (@eq:mhgs-kernel) và các tập nhỏ của Metropolis bước ngẫu nhiên (@prop:mhgs-rwm-irreducible). Từ P3, bạn cần kỳ vọng có điều kiện (@thm:cexp-properties), [[martingale|martingale]] (@def:mart-martingale), [[lindeberg-feller-theorem|định lý Lindeberg-Feller]] (@thm:lind-lindeberg-feller) và định lý liên tục Lévy (@thm:chf-levy-continuity). Từ P4, bạn cần độ trôi của một xích đếm được (@prop:drift-geometric) và [[markov-chain-clt|định lý giới hạn trung tâm cho xích Markov]] (@thm:renw-chain-clt). Từ P1, bạn cần bất đẳng thức [[coupling|ghép cặp]] (@lem:coupling-inequality).
