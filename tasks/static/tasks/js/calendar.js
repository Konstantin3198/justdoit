'use strict';

const MONTH_NAMES = [
  'January', 'February', 'March', 'April', 'May', 'June',
  'July', 'August', 'September', 'October', 'November', 'December'
];

function create_cell(index,isCurrentDate=false,isCurrentMonth=false){
  const div = document.createElement('div');
  div.textContent=index;
  div.classList.add(
    'border',
    'border-gray-300',
    'text-[#252525]',
    'h-28',
    'grid',
    'place-items-center',
    'rounded-sm'
  );
  if(isCurrentDate){
    div.classList.add('bg-indigo-500','font-bold');
  }
  if(!isCurrentMonth){
    div.classList.add('opacity-30');
  }
  return div;
}

class Calendar{
  constructor(header_id,main_id){
    const today = new Date();
    this.month = today.getMonth() + 1;
    this.year = today.getFullYear();
    this.header_id = header_id;
    this.main_id = main_id;
  }

  isLeapYear(year){
    return (year % 4 === 0 && year % 100 !== 0) || year % 400 ===0;
  }

  getMonthDays(month,year){
    let days=0;
    if( month === 1 || month === 3 || month === 5 || month === 7 || month === 8 || month === 10 || month === 12){
      days=31;
    }
    if( month === 4 || month === 6 || month === 9 || month === 11 ){
      days=30;
    }
    if( month ===2 && this.isLeapYear(year)){
      days=29;
    }
    if(month === 2 && !this.isLeapYear(year)){
      days=28;
    }
    return days;
  }
  
  erase(){
    const main_div=document.getElementById(this.main_id);
    if(!main_div) return;
    main_div.replaceChildren();
  }

  draw_header(){
    const header=document.getElementById(this.header_id);
    if(!header) return;
    header.textContent = `${MONTH_NAMES[this.month-1]}  ${this.year}`;
  }

  getMonthOffset(month,year){
    const offset=new Date(year,month-1,1).getDay();
    return offset === 0?0:offset-1;
  }

  draw(){
    const main_div=document.getElementById(this.main_id);
    if(!main_div) return;
    this.erase();
    const grid_cells=42;

    const [curr_date,curr_month]=[new Date().getDate(),new Date().getMonth()+1];

    const prev_offset = this.getMonthOffset(this.month,this.year);
    const monthDays=this.getMonthDays(this.month,this.year);
    const prevmonthDays=this.getMonthDays(this.month-1,this.year);
    
    const next_offset=grid_cells-prev_offset-monthDays;
    const month_divs=[];
    
    for(let i=prevmonthDays-prev_offset+1;i<=prevmonthDays;++i){
      month_divs.push(create_cell(i));
    }
   
    for(let i=1;i<=monthDays;++i){
      if(i===curr_date){
        month_divs.push(create_cell(i,true,true));
        continue;
      }
      month_divs.push(create_cell(i,false,true));
    }
    
    for(let i=1;i<=next_offset;++i){
      month_divs.push(create_cell(i));
    }

    main_div.append(...month_divs);
    this.draw_header();
  }

  today(){
    const now = new Date();
    this.year = now.getFullYear();
    this.month = now.getMonth()+1;
    this.draw();
  }

  nextMonth(){
    if( this.month >= 1 && this.month < 12 ){
      ++this.month;
    }
    else{
      this.month=1;
      ++this.year;
    }
    this.draw();
  }

  prevMonth(){
    if( this.month > 1 && this.month <= 12 ){
      --this.month;
    }
    else{
      this.month=12;
      --this.year;
    }
    this.draw();
  }
}

window.addEventListener('DOMContentLoaded',(e)=>{
  const calendar = new Calendar('calendar_header','calendar_main');
  calendar.today();

  const backwardButton = document.getElementById('backward');
  backwardButton?.addEventListener('click',(e)=>{
    calendar.prevMonth();
  });

  const forwardButton = document.getElementById('forward');
  forwardButton?.addEventListener('click',(e)=>{
    calendar.nextMonth();
  });

  const todayButton = document.getElementById('today');
  todayButton?.addEventListener('click',(e)=>{
    calendar.today();
  });
});

