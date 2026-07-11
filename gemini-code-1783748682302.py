import streamlit as st

def check_keywords(text, include_lists, exclude_lists=None):
    """
    include_lists: [ ['필수1', '유의어1'], ['필수2', '유의어2'] ] (각 하위 리스트 중 하나 이상 포함 시 통과)
    exclude_lists: [ '오개념1', '오개념2' ] (포함 시 감점 또는 오답 처리)
    """
    if not text: return False, "답안이 입력되지 않았습니다."
    
    # 오개념 검사
    if exclude_lists:
        for word in exclude_lists:
            if word in text:
                return False, f"오개념(금지어) 포함: '{word}'"
                
    # 필수 의미(키워드) 검사
    for synonyms in include_lists:
        if not any(syn in text for syn in synonyms):
            return False, f"다음 의미를 포함해야 합니다: {synonyms[0]}"
            
    return True, "정답 요건 충족"

def check_explanation_method(text):
    """(대조), (예시), (인과) 등 괄호로 명시된 설명 방법의 특성이 실제 문장에 있는지 검증"""
    if "(대조)" in text or "(비교)" in text:
        if not any(w in text for w in ["반면", "차이", "다르다", "달리", "비해", "지만"]):
            return False, "대조/비교의 특성(차이점을 나타내는 표현)이 부족합니다."
    if "(예시)" in text:
        if not any(w in text for w in ["예를 들어", "예컨대", "등의"]):
            return False, "예시의 특성(구체적 사례 제시 표현)이 부족합니다."
    if "(인과)" in text:
        if not any(w in text for w in ["때문에", "따라서", "그러므로", "이유는", "원인은"]):
            return False, "인과의 특성(원인과 결과 표현)이 부족합니다."
    return True, "설명 방법 특성 확인"

def main():
    st.set_page_config(page_title="서논술형 자동 채점기", layout="wide")
    st.title("📝 2회고사 대비 서논술형 자동 채점 시스템")
    st.markdown("성취기준(9국03-01, 9국06-03) 기반 설명 방법 및 복합양식성 평가")

    tab1, tab2, tab3 = st.tabs(["1회차: 사회적 촉진/억제", "2회차: 정전기", "3회차: 인공 지능 그림"])

    # ------------------ 1회차 ------------------
    with tab1:
        st.header("1회차: 과제 난이도에 따른 효율적인 학습 전략")
        q1_1 = st.text_input("1-(1) 들어갈 내용:", key="t1_q1_1")
        q1_2 = st.text_input("1-(2) 들어갈 내용:", key="t1_q1_2")
        q1_3 = st.text_input("1-(3) 들어갈 내용:", key="t1_q1_3")
        
        q2_1 = st.text_area("2-(1) 문장 작성 (설명방법 괄호 표기):", key="t1_q2_1")
        q2_2 = st.text_area("2-(2) 문장 작성 (설명방법 괄호 표기):", key="t1_q2_2")
        
        q3_1 = st.text_area("3-(1) 시각 요소(A) 및 효과:", key="t1_q3_1")
        q3_2 = st.text_area("3-(2) 청각 요소(B) 및 효과:", key="t1_q3_2")

        if st.button("1회차 채점하기", key="btn1"):
            st.subheader("📊 채점 결과")
            # 문항 1
            res1_1 = check_keywords(q1_1, [["쉬운", "취미", "친숙한", "노력"]])
            res1_2 = check_keywords(q1_2, [["차분하게", "혼자", "집중"]])
            res1_3 = check_keywords(q1_3, [["사회적 억제"]])
            st.write("**[서·논술형 1]**")
            st.write(f"(1) {res1_1[1]} / (2) {res1_2[1]} / (3) {res1_3[1]}")
            
            # 문항 2
            st.write("**[서·논술형 2]**")
            res2_1 = check_keywords(q2_1, [["친숙한", "쉬운", "함께", "도서관", "커피숍"]])
            res2_2 = check_keywords(q2_2, [["어려운", "복잡한", "혼자", "집중"]])
            chk_m1, chk_m2 = check_explanation_method(q2_1), check_explanation_method(q2_2)
            if res2_1[0] and res2_2[0] and chk_m1[0] and chk_m2[0]:
                st.success("통과: 논리적 흐름과 설명 방법이 적절합니다.")
            else:
                st.error(f"보완 필요: {res2_1[1]} | {res2_2[1]} | {chk_m1[1]} | {chk_m2[1]}")
            
            # 문항 3
            st.write("**[서·논술형 3]**")
            res3_1 = check_keywords(q3_1, [["혼자", "집중", "조용한", "어려운"]])
            res3_2 = check_keywords(q3_2, [["최소한", "소리 없음", "초침", "어려운", "집중"]])
            st.write(f"시각(A): {res3_1[1]} | 청각(B): {res3_2[1]}")

            with st.expander("💡 모범 답안 보기"):
                st.markdown("""
                **[문항 1]** (1) 비교적 쉬운 취미나 친숙한 과목 (2) 차분하게 혼자 집중 (3) 사회적 억제
                **[문항 2]** 
                - (예시/대조형) (1) 예컨대 친숙한 과목은 도서관에서 함께 하는 것이 좋다.(예시) (2) 반면 어려운 과제는 혼자 집중해야 한다.(대조)
                **[문항 3]** 
                - (A) 독서실에서 혼자 어려운 문제를 푸는 모습 / (효과) 어려운 과제는 타인의 존재 없이 집중해야 함을 보여줌.
                """)

    # ------------------ 2회차 ------------------
    with tab2:
        st.header("2회차: 정전기의 특징 (흐르는 물과 고여 있는 물)")
        q1_1 = st.text_input("1-(1) 들어갈 내용:", key="t2_q1_1")
        q1_2 = st.text_input("1-(2) 들어갈 내용:", key="t2_q1_2")
        q1_3 = st.text_input("1-(3) 들어갈 내용:", key="t2_q1_3")
        
        q2_1 = st.text_area("2-(1) 문장 작성:", key="t2_q2_1")
        q2_2 = st.text_area("2-(2) 문장 작성:", key="t2_q2_2")
        
        q3_1 = st.text_area("3-(1) 시각 요소(A) 및 효과:", key="t2_q3_1")
        q3_2 = st.text_area("3-(2) 청각 요소(B) 및 효과:", key="t2_q3_2")

        if st.button("2회차 채점하기", key="btn2"):
            st.subheader("📊 채점 결과")
            # 문항 1 (오개념 방지 적용)
            res1_1 = check_keywords(q1_1, [["고여", "물"]], exclude_lists=["흐르는"])
            res1_2 = check_keywords(q1_2, [["정지", "머물러", "이동하지"]], exclude_lists=["이동함"])
            res1_3 = check_keywords(q1_3, [["위험하지 않음", "피해 없음"]], exclude_lists=["약하다"])
            st.write("**[서·논술형 1]**")
            st.write(f"(1) {res1_1[1]} / (2) {res1_2[1]} / (3) {res1_3[1]}")
            
            # 문항 2
            st.write("**[서·논술형 2]**")
            res2_1 = check_keywords(q2_1+q2_2, [["흐르는 물", "고여", "물"], ["전압", "머물러", "위험하지"]])
            chk_m = check_explanation_method(q2_1+q2_2)
            if res2_1[0] and chk_m[0]:
                st.success("통과: 특징 비유와 인과/대조 구조가 잘 드러납니다.")
            else:
                st.error(f"보완 필요: {res2_1[1]} | {chk_m[1]}")
                
            # 문항 3
            st.write("**[서·논술형 3]**")
            res3_1 = check_keywords(q3_1, [["정지", "잔잔", "평화", "호수", "댐"], ["머물러", "위험하지"]], exclude_lists=["폭포", "파도"])
            res3_2 = check_keywords(q3_2, [["소리 없음", "조용한", "찰랑", "바람"], ["머물러", "위험하지"]])
            st.write(f"시각(A): {res3_1[1]} | 청각(B): {res3_2[1]}")

            with st.expander("💡 모범 답안 보기"):
                st.markdown("""
                **[문항 1]** (1) 높은 곳에 고여 있는 물 (2) 전하가 이동하지 않고 머물러 있음 (3) 위험하지 않음
                **[문항 2]** 
                - (대조/인과형) (1) 실생활 전기가 흐르는 물이라면 정전기는 고여 있는 물과 같다.(대조) (2) 전압은 높지만 전하가 머물러 있어 위험하지 않다.(인과)
                **[문항 3]** 
                - (A) 잔잔한 호수 (B) 가볍게 찰랑이는 물소리 / (공통 효과) 전하가 이동하지 않아 위험하지 않다는 특성 부각.
                """)

    # ------------------ 3회차 ------------------
    with tab3:
        st.header("3회차: 인공 지능 그림을 바라보는 시각")
        q1_1 = st.text_input("1-(1) 들어갈 내용:", key="t3_q1_1")
        q1_2 = st.text_input("1-(2) 들어갈 내용 (근거 및 결론 포함):", key="t3_q1_2")
        q1_3 = st.text_input("1-(3) 들어갈 내용:", key="t3_q1_3")
        
        q2_1 = st.text_area("2-(1) 문장 작성:", key="t3_q2_1")
        q2_2 = st.text_area("2-(2) 문장 작성:", key="t3_q2_2")
        
        q3_1 = st.text_area("3-(1) 시각 요소(A) 및 효과:", key="t3_q3_1")
        q3_2 = st.text_area("3-(2) 청각 요소(B) 및 효과:", key="t3_q3_2")

        if st.button("3회차 채점하기", key="btn3"):
            st.subheader("📊 채점 결과")
            # 문항 1 (결론 방향 명확성 확인)
            res1_1 = check_keywords(q1_1, [["로봇", "완벽", "실수 없이"]])
            res1_2 = check_keywords(q1_2, [["감정", "철학", "경험"], ["예술로 보기 어렵다", "아니다", "어려움"]]) # 결론 포함 필수
            res1_3 = check_keywords(q1_3, [["상징적 가치", "범주 확장", "큰 변화"]])
            st.write("**[서·논술형 1]**")
            st.write(f"(1) {res1_1[1]} / (2) {res1_2[1]} / (3) {res1_3[1]}")
            
            # 문항 2
            st.write("**[서·논술형 2]**")
            res2_1 = check_keywords(q2_1+q2_2, [["인간", "경험", "감정"], ["인공 지능", "철학", "없다", "예술"], ["상징적 가치", "확장"]])
            chk_m = check_explanation_method(q2_1+q2_2)
            if res2_1[0] and chk_m[0]:
                st.success("통과: AI 예술과 인간 예술의 차이 및 의의가 잘 서술되었습니다.")
            else:
                st.error(f"보완 필요: {res2_1[1]} | {chk_m[1]}")
                
            # 문항 3
            st.write("**[서·논술형 3]**")
            res3_1 = check_keywords(q3_1, [["땀", "노력", "열정", "고뇌"], ["경험", "감정", "내외부적"]])
            res3_2 = check_keywords(q3_2, [["숨소리", "따뜻한", "감동"], ["경험", "감정", "내외부적"]])
            st.write(f"시각(A): {res3_1[1]} | 청각(B): {res3_2[1]}")

            with st.expander("💡 모범 답안 보기"):
                st.markdown("""
                **[문항 1]** (1) 로봇의 완벽한 스케이팅 (2) 독자적 철학과 감정이 없어 예술로 보기 어렵다 (3) 예술의 범주를 넓힌 상징적 가치
                **[문항 2]** 
                - (분석/대조형) (1) 진정한 예술은 작가의 고유한 감정과 경험 등 여러 요소로 이루어진다.(분석) (2) 반면 AI 그림은 이러한 독자적 이야기나 감정이 없다는 한계가 있다.(대조)
                **[문항 3]** 
                - (A) 땀 흘리며 캔버스에 그리는 모습 (B) 따뜻한 선율의 음악 / (공통 효과) 완벽한 기술이 아닌 인간의 경험과 온기가 담긴 진정한 예술의 가치를 강조.
                """)

if __name__ == '__main__':
    main()