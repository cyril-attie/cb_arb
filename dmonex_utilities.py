'''prints a table describing the evolution of the quantity of money when a bank appears
use provide optional parameters

'''
import sys
import pprint
import matplotlib.pyplot as plt

class monetary_economics_simulation():
    def __init__(self, p_sim_duration_years=300, sim_inflation_interest=0.025, sim_deflation_interest=0.06):
        self.years = p_sim_duration_years
        self.inflation_i = sim_inflation_interest
        self.deflation_i = sim_deflation_interest
        self.inflation_flag = True
        self.table = self.initialize_table()
        self.simulate()
		
    def simulate(self):
        for i in self.table['years']:
            self.compute_year(i)

    def is_inflation(self, year):
        return self.table['current_year_int_pctg'][year-1] == self.inflation_i
    
    def get_interest_rate(self, year):
        t = self.table
        if (t['circulating_bills'][year] < t['price_index_max_circ'][year] * 0.98):
            return self.inflation_i
        return self.deflation_i 

    def plot(self):
        # Data for plotting
        fig, ax = plt.subplots()
        ax.plot('years', 'existing_bills', data=self.table, label="M2")
        ax.plot('years', 'circulating_bills', data=self.table, label="Circulating")
        ax.plot('years', 'debt_bal_before_int', data=self.table, label= "Debt")
        ax.plot('years', 'current_year_interest', data=self.table, label= 'interest')
        
        ax.legend()

        ax.set(xlabel='time (years)', ylabel='M2 ($)',
            title='M2 in time')
        ax.grid()

        fig.savefig("test.png")
        plt.show()

    def compute_year(self, year):
        if (year):
            t = self.table
            m2 = t['existing_bills'][year-1] 

			# BILLS IN BANK ACCOUNTING
            new_debt = (self.is_inflation(year) * max(0.1 * m2, 0.5 * (t['price_index_max_circ'][year] - t['circulating_bills'][year])))
            last_year_interest = t['current_year_interest'][year - 1]
            t['bills_in_bank'][year] = t['bills_in_bank'][year-1] + last_year_interest 
            if (t['bills_in_bank'][year] > new_debt):
                t['bills_in_bank'][year] -= new_debt
                issuance = 0
            else:
                issuance = new_debt - t['bills_in_bank'][year]
                t['bills_in_bank'][year] = 0
            # ISSUED AND RETURNED BILLS
            t['issued_bills'][year] = issuance
            t['returned_bills'][year] = last_year_interest	
            # CIRCULATION ACCOUNTING
            t['existing_bills'][year] = m2 + issuance
            t['circulating_bills'][year] = t['existing_bills'][year] - t['bills_in_bank'][year]
            t['price_index_max_circ'][year] = max(t['price_index_max_circ'][year - 1], t['circulating_bills'][year])
            t['debt_bal_before_int'][year] = t['debt_bal_after_int'][year - 1] * (1 + t['current_year_int_pctg'][year])
            t['current_year_int_pctg'][year] = self.get_interest_rate(year)
            t['current_year_interest'][year] = t['current_year_int_pctg'][year] * t['debt_bal_before_int'][year]
            t['debt_bal_after_int'][year] = t['debt_bal_before_int'][year] + t['current_year_interest'][year] + issuance
        return

    def initialize_table(self):
        return {'years':tuple(range(self.years+1)),
                'price_index_max_circ':[100]*(self.years+1),
                'existing_bills':[100]*(self.years+1),
                'circulating_bills':[100]*(self.years+1),
                'bills_in_bank':[0]*(self.years+1),
                'issued_bills': [0]*(self.years+1),
                'returned_bills':[0]*(self.years+1),
                'debt_bal_before_int':[0]*(self.years+1),
                'current_year_int_pctg':[self.inflation_i]*(self.years+1),
                'current_year_interest':[0]*(self.years+1),
                'debt_bal_after_int':[0]*(self.years+1)		} 

    def __str__(self):
        titles = [  'YEAR', 
                    'MAX_CIR',
                    '__M2_',
                    'CIRC',
                    'INBANK',
                    'ISSUE',
                    'RETURN',
                    'BEG_DE',
                    'INT%',
                    'INT$',
                    'END_DBT']

        result = '\t'.join(titles) + '\n'
        for i in range(self.years + 1):
            if ((i <= (self.years / 3)) or (i % (self.years / 8) == 0)):
                for x in self.table.keys():
                    result += str(round(self.table[x][i], 2)) + '\t'
                result += '\n'
        self.plot()
        return result


if __name__ == '__main__':
    # automatic example when used from the command line

    sim_duration = 300
    sim_inflation_interest = 0.02
    sim_deflation_interest = 0.08

    if len(sys.argv) == 1:
        pass
    if len(sys.argv) >= 2:
        sim_duration = int(sys.argv[1])
    if len(sys.argv) >= 3:
        sim_inflation_interest = float(sys.argv[2])
    if len(sys.argv) >= 4:
        sim_deflation_interest = float(sys.argv[3])

    print(f'simulation duration = {sim_duration}\ninflationnary interest rate\
 = {sim_inflation_interest}\nDeflationnary interest rate = {sim_deflation_interest}\n')
    bt = monetary_economics_simulation(sim_duration, sim_inflation_interest, sim_deflation_interest)
    print(bt)
 
