---
title: "Mạch Boole, P/poly và định lý Karp-Lipton"
source: content/D14-computational-complexity/06-circuits/index.md
source_hash: "86e517ba"
translator: agent
reviewed_by: ""
---

Ba người bỏ phiếu, và đa số quyết định. Một mạch đọc ba lá phiếu và đưa ra kết quả thì cần bao nhiêu cổng? Nếu mỗi cổng được phép tính một hàm bất kỳ của hai bit, thì bốn cổng là đủ (@fig:ckts-majority), còn ba cổng thì không đủ. Một mạch có số đầu vào cố định. Vì vậy một tập từ cần một mạch cho mỗi độ dài, và không có gì quy định các mạch cho những độ dài khác nhau liên hệ với nhau ra sao. Chương này so sánh những họ mạch như vậy với các máy.

::: figure fig:ckts-majority {fig=d14-ckts-majority width=0.85}
Một mạch có bốn cổng tính đa số của ba bit. Cổng $\oplus$ bằng $1$ nếu hai đầu vào của nó khác nhau, và cổng $\wedge$ bằng $1$ nếu cả hai đầu vào của nó đều là $1$.
:::

## Mục tiêu

Sau chương này bạn có thể:

- biến một máy chạy trong thời gian $T$ thành các mạch có $O(T \log T)$ cổng;
- chỉ ra rằng giá trị của một mạch là một bài toán P-đầy đủ;
- chứng minh bằng một phép đếm rằng phần lớn các hàm của $n$ biến cần nhiều hơn $2^n/(2n)$ cổng;
- loại bỏ các đồng xu nhờ một lời khuyên hoặc nhờ một bộ sinh;
- chứng minh rằng $\mathrm{SAT}$ không có mạch nhỏ nếu hệ phân cấp đa thức không dừng ở mức $2$;
- đặt $\mathrm{L}$ và $\mathrm{NL}$ vào giữa hai lớp mạch có độ sâu nhỏ;
- chỉ dùng năm trạng thái để tính những gì một mạch có độ sâu nhỏ tính được.

## Kiến thức cần có

Bạn cần phép mô phỏng theo một thời gian biểu (@sec:npcr-short), không gian lôgarit (@sec:spcx-log-space), hệ phân cấp đa thức (@sec:phie-levels) và phép giảm sai số (@sec:bppr-amplify). Từ F5 bạn cần máy một băng và lớp $\mathrm{P}$ (@def:pnp-time-class). Mục về định lý Barrington dùng các hoán vị và các chu trình của chúng (@def:cycle-decomposition).
